// Daily batch: pick N unused topics, render each Short with its own soundtrack, write YouTube metadata.
// Usage: node daily.js [--count 5] [--date YYYY-MM-DD] [--out out]
// Output: out/<date>/<topic>.mp4 + out/<date>/batch.json ; state/used.json records what was rendered.
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const TOPICS = require('./topics');
const { renderTopic, getTimeline } = require('./render');
const { renderOutro, appendOutro, OUTRO_SUBS } = require('./outro');

// YouTube titles are capped at 100 characters: use the shorter form instead of cutting off the episode number
const fitTitle = (full, short) => (full.length <= 100 ? full : short.slice(0, 100));

// English captions (.srt) uploaded with each video: [{text, start, end}] in seconds
function writeSrt(file, subs) {
  const ts = x => { const ms = Math.round(x * 1000); const p = (n, w = 2) => String(n).padStart(w, '0');
    return `${p(Math.floor(ms / 3600000))}:${p(Math.floor(ms / 60000) % 60)}:${p(Math.floor(ms / 1000) % 60)},${p(ms % 1000, 3)}`; };
  const rows = subs.filter(s => s.text && s.end > s.start).sort((a, b) => a.start - b.start);
  fs.writeFileSync(file, rows.map((s, i) => `${i + 1}\n${ts(s.start)} --> ${ts(s.end)}\n${s.text}\n`).join('\n'));
}
const withOutroSubs = (subs, len) => a.includes('--no-outro') ? subs : [...subs, ...OUTRO_SUBS.map(o => ({ ...o, start: o.start + len, end: o.end + len }))];
const { buildEpisode } = require('./longvideo');
const { buildSong } = require('./song');
const { renderThumbnail } = require('./thumbnail');
const { pickCompilation, pickFreshCompilation, buildCompilation } = require('./compile');
const { buildBedtime } = require('./bedtime');
const { buildMarble, buildMarbleMix, marbleLearn, SHAPE_WORD, listOf, MODELS: MARBLE_MODELS } = require('./marble');

const a = process.argv.slice(2);
const flag = (n, d) => (a.includes(n) ? a[a.indexOf(n) + 1] : d);
const COUNT = Number(flag('--count', 0));
const DATE = flag('--date', new Date().toISOString().slice(0, 10));
const OUT = path.join(flag('--out', 'out'), DATE);
const STATE = path.join(__dirname, 'state', 'used.json');
// story episodes: order of preference by series (channel data: ABC/numbers/shapes/animals get ~10x the views)
const SERIES_RANK = ['ABC Adventures', 'Counting to Ten', 'Shape Sort', 'Animal Homes', 'Music Time', "What's Missing?", "Coco's Fruit Shop", 'Opposites', 'Kind Friends', 'Weather Friends'];
const SCENE_OF = { vehicle: 'animal' }; // templates that reuse another template's scene
const sceneFor = t => path.join(__dirname, 'scenes', `${SCENE_OF[t.template] || t.template || 'draw-shape'}.html`);

function pickTopics() {
  const used = fs.existsSync(STATE) ? JSON.parse(fs.readFileSync(STATE, 'utf8')) : {};
  // never repeat: only topics that were never rendered before, in their natural order
  const fresh = TOPICS.filter(t => !used[t.id]);
  const lastUse = k => TOPICS.filter(t => (t.template || 'draw-shape') === k).map(t => used[t.id] || '').sort().pop() || '';
  // one queue per template (shapes, numbers, ...); take from each in turn so every day is a mix
  const queues = {};
  for (const t of fresh) (queues[t.template || 'draw-shape'] ||= []).push(t);
  const order = Object.keys(queues).sort((a, b) => lastUse(a).localeCompare(lastUse(b)) || a.localeCompare(b));
  const picked = [], shapes = new Set();
  while (picked.length < COUNT && order.some(k => queues[k].length)) {
    for (const k of order) {
      if (picked.length >= COUNT) break;
      const q = queues[k];
      const i = q.findIndex(t => !t.shape || !shapes.has(t.shape));
      if (i < 0) { q.length = 0; continue; }
      const [t] = q.splice(i, 1);
      picked.push(t); if (t.shape) shapes.add(t.shape);
    }
  }
  // what is left after today, per template, so the daily task can warn early and ask for new topics
  const left = {};
  for (const t of fresh) if (!picked.includes(t)) left[t.template || 'draw-shape'] = (left[t.template || 'draw-shape'] || 0) + 1;
  return { picked, used, left };
}

const tag = w => '#' + String(w).toLowerCase().replace(/[^a-z0-9]/g, '');
// YouTube ignores every hashtag on a video that has more than 60, and treats a long list as over-tagging;
// 15 relevant ones is the safe maximum. The first 3 are shown above the title, so the most specific come first.
const MAX_HASHTAGS = 15;
const tags = (...ws) => [...new Set(ws.flat(2).filter(Boolean).map(tag).filter(t => t.length > 2))].slice(0, MAX_HASHTAGS).join(' ');
const learnTags = ep => (ep.learn || []).filter(l => l.trim().split(/\s+/).length <= 2); // "bakery food" → #bakeryfood
const HASH = {
  story: ['kidscartoon', 'cartoonforkids', 'toddlerlearning', 'preschoollearning', 'learnenglish', 'kidslearning', 'educationalvideos', 'kidsvideos'],
  trip: ['fieldtrip', 'virtualfieldtrip'],
  home: ['mamaandmilo', 'everydaylife', 'firstwords'],
  series: ['doodletown', 'cartoonseries'],
  song: ['kidssongs', 'songsforkids', 'singalong', 'toddlersongs'],
  marble: ['marblerace', 'marblerun', 'whowins', 'satisfying', 'learncolors', 'colorsforkids', 'shapesforkids'],
};

function episodeMetadata(ep) {
  return {
    title: fitTitle(`${ep.title} ${ep.emoji} | Doodle Pals Cartoon for Kids`, `${ep.title} ${ep.emoji} | Doodle Pals`), // short and natural (YouTube Kids quality principles)
    description: [
      `${ep.title} ${ep.emoji} — a new Doodle Pals story with Penny the Pencil, Ellie the Eraser and Coco the Crayon!`,
      '',
      `🎯 What your child learns: ${ep.learn.join(', ')}.`,
      'Gentle, original 2D animation and songs in simple English for kids aged 2–6.',
      'Sing along, count along and answer the questions — the friends wait for you!',
      '',
      'Grown-ups: watch together and pause to answer the questions out loud. 💛',
      '',
      tags(ep.hashtags, 'doodlepals', learnTags(ep), HASH.story),
    ].join('\n'),
    tags: ['kids cartoon', 'cartoon for toddlers', 'learn english for kids', 'preschool learning', 'educational cartoon', ...ep.learn, 'Doodle Pals', 'Penny the Pencil', 'Ellie the Eraser', 'Coco the Crayon'],
    categoryId: '27',
    madeForKids: true,
  };
}

// trips (every 2 days): the Doodle Pals visit a place (zoo, farm, aquarium, countries...)
// real recorded sounds used in a video -> attribution lines (CC BY / BY-SA need them; PD/CC0 credited too, it is free)
function soundCredits(sounds) {
  if (!sounds || !sounds.length) return [];
  return ['', '🔊 Real sounds from Wikimedia Commons:',
    ...sounds.map(s => `${s.name}: "${s.title.replace(/^File:/, '').replace(/\.\w+$/, '')}"${s.artist ? ' by ' + s.artist : ''} (${s.license}) ${s.page}`)];
}

function tripMetadata(ep, sounds) {
  return {
    title: fitTitle(`${ep.title} ${ep.emoji} ${ep.learn[0].replace(/\b[a-z]/g, c => c.toUpperCase())} for Kids | Doodle Pals`, `${ep.title} ${ep.emoji} | Doodle Pals Trip for Kids`),
    description: [
      `${ep.title} ${ep.emoji} Hop on the bus with Penny the Pencil, Ellie the Eraser and Coco the Crayon!`,
      '',
      `🎯 What your child learns: ${ep.learn.join(', ')}.`,
      'Gentle, original 2D animation and songs in simple English for kids aged 2–6. Answer the questions and move along — the friends wait for you!',
      '',
      `Grown-ups: ${ep.grownups || 'move, sing and count along together with your little one!'} 💛`,
      '',
      ...soundCredits(sounds),
      '',
      tags(ep.hashtags, 'doodlepals', HASH.trip, learnTags(ep), HASH.story),
    ].join('\n'),
    tags: ['field trip for kids', 'virtual field trip', 'kids cartoon', 'learn english for kids', 'preschool learning', 'educational cartoon', ...ep.learn, 'Doodle Pals'],
    categoryId: '27',
    madeForKids: true,
  };
}

// Doodle Town series: title says the episode number so viewers can follow the order
// the vertical Short cut from a trip film or a Doodle Town episode ({{FULL_URL}} is filled in by upload.py)
function episodeShortMetadata(ep, sounds, kind) {
  const name = kind === 'series' ? `Doodle Town Ep ${ep.episode}` : kind === 'home' ? `Mama & Milo Ep ${ep.episode}` : 'Doodle Pals';
  return {
    title: `${ep.title} ${ep.emoji} ${name} #shorts`.slice(0, 100),
    description: [
      `${ep.title} ${ep.emoji} ${ep.blurb || ''}`.trim(),
      '',
      `🎯 What your child learns: ${ep.learn.join(', ')}.`,
      '',
      `🎬 Watch the full ${kind === 'trip' ? 'video' : 'episode'}: {{FULL_URL}}`,
      '',
      ...soundCredits(sounds),
      '',
      tags('shorts', ep.hashtags, 'doodlepals', HASH[kind] || [], learnTags(ep), HASH.story),
    ].join('\n'),
    tags: ['kids cartoon', 'cartoon for kids', 'learning for toddlers', ...ep.learn, 'Doodle Pals', 'shorts'],
    categoryId: '27',
    madeForKids: true,
  };
}

// Mama & Milo (daily, ~7 min): Mama Marker shows her little one the home and the world outside
function homeMetadata(ep, sounds) {
  return {
    title: fitTitle(`${ep.title} ${ep.emoji} ${ep.skill} | Mama & Milo Ep ${ep.episode}`, `${ep.title} ${ep.emoji} | Mama & Milo Ep ${ep.episode}`),
    description: [
      `${ep.title} ${ep.emoji} Mama & Milo, episode ${ep.episode}! ${ep.blurb}`,
      '',
      `🎯 What your child learns: ${ep.learn.join(', ')}.`,
      'Mama Marker and her little one Milo learn about everyday life together — at home and out in the world. Gentle, original 2D animation in simple English for kids aged 2–6.',
      '',
      `Grown-ups: ${ep.grownups || 'name the things around you together and practise the words every day!'} 💛`,
      '',
      ...soundCredits(sounds),
      '',
      tags(ep.hashtags, 'mamaandmilo', 'doodlepals', learnTags(ep), HASH.home, HASH.story),
    ].join('\n'),
    tags: ['mama and milo', 'kids cartoon', 'cartoon for toddlers', 'learn english for kids', 'first words', 'preschool learning', 'educational cartoon', ...ep.learn, 'Doodle Pals'],
    categoryId: '27',
    madeForKids: true,
  };
}

function seriesMetadata(ep, sounds) {
  return {
    // the skill parents search for goes in the title (top videos on the channel are all one-skill learning videos)
    title: ep.skill ? fitTitle(`${ep.title} ${ep.emoji} ${ep.skill} | Doodle Town Ep ${ep.episode}`, `${ep.title} ${ep.emoji} | Doodle Town Ep ${ep.episode}`) : fitTitle(`${ep.title} ${ep.emoji} Doodle Town Ep ${ep.episode} | Doodle Pals Cartoon for Kids`, `${ep.title} ${ep.emoji} | Doodle Town Ep ${ep.episode}`),
    description: [
      `${ep.title} ${ep.emoji} Doodle Town, episode ${ep.episode}! ${ep.blurb}`,
      '',
      `🎯 What your child learns: ${ep.learn.join(', ')}.`,
      'Meet the friends of Doodle Town: Penny the Pencil, Ellie the Eraser, Coco the Crayon, Rory the Ruler, Gigi the Glue, Pip the Paintbrush, little Tiny — and cheeky Smudge! Gentle, original 2D animation in simple English for kids aged 2–6.',
      '',
      'Grown-ups: answer the questions together and talk about the small lesson of the day. 💛',
      ...soundCredits(sounds),
      '',
      tags(ep.hashtags, 'doodletown', 'doodlepals', learnTags(ep), HASH.series, HASH.story),
    ].join('\n'),
    tags: ['doodle town', 'kids cartoon', 'cartoon for toddlers', 'preschool cartoon', 'learn english for kids', 'educational cartoon', ...ep.learn, 'Doodle Pals'],
    categoryId: '27',
    madeForKids: true,
  };
}

// songs (every 2 days, on the days without a trip): routines, home, drawing, places
// the vertical Short cut from a song: points to the full song ({{FULL_URL}} is filled in by upload.py)
// marble race Short ("Who wins?"): one model a day from marble/models.js
function marbleMetadata(model, tl, sounds) {
  const shapes = model.shapes.map(x => SHAPE_WORD[x] || x);
  return {
    title: `Who Wins? 🏁 ${model.title} Marble Race | Doodle Pals #shorts`.slice(0, 100),
    description: [
      `Who wins the ${model.title} marble race? 🏁 Pick a color: ${listOf(model.marbles.map(c => c.toLowerCase()))}!`,
      `Watch the track being built with ${listOf(shapes)}, then count down 3-2-1 and cheer for your marble!`,
      '',
      `🎯 What your child learns: ${marbleLearn(model).join(', ')}.`,
      'Every bounce plays a note of a children\'s tune. Gentle, satisfying races for kids aged 2–6 — a new race every day!',
      '',
      'Grown-ups: ask your little one to pick a color before the race, and name the shapes together. 💛',
      ...soundCredits(sounds),
      '',
      tags('shorts', 'marblerace', 'whowins', 'doodlepals', model.shapes.map(x => SHAPE_WORD[x] || x), HASH.marble, HASH.story),
    ].join('\n'),
    tags: ['marble race', 'marble run', 'who wins', 'satisfying video for kids', 'learn colors', 'shapes for kids', ...shapes, 'kids cartoon', 'Doodle Pals', 'shorts'],
    categoryId: '27',
    madeForKids: true,
  };
}

function marbleMixMetadata(mix, sounds) {
  const fmt = x => `${Math.floor(x / 60)}:${String(Math.floor(x % 60)).padStart(2, '0')}`;
  const n = mix.races.length;
  return {
    title: `Who Wins? 🏁 ${n} Marble Races for Kids | Satisfying Color Race | Doodle Pals`.slice(0, 100),
    description: [
      `${n} marble races in a row! 🏁 Pick a color before each race and see who wins. Every track is built from a different family of shapes.`,
      '',
      `🎯 What your child learns: colors, shapes, counting and guessing — while every bounce plays a children's tune.`,
      'Gentle, satisfying races for kids aged 2–6.',
      '',
      '⏱️ Races:',
      ...mix.chapters.map(c => `${fmt(c.t)} ${c.title}`),
      '',
      'Grown-ups: pause before each race and let your child pick a marble. 💛',
      ...soundCredits(sounds),
      '',
      tags('marblerace', 'whowins', 'doodlepals', 'marblerun', 'satisfying', 'learncolors', 'shapesforkids', 'colorsforkids', HASH.story),
    ].join('\n'),
    tags: ['marble race', 'marble run', 'who wins', 'marble race compilation', 'satisfying video for kids', 'learn colors', 'shapes for kids', 'kids cartoon', 'Doodle Pals'],
    categoryId: '27',
    madeForKids: true,
  };
}

function songShortMetadata(sg, sounds) {
  // chorus lines are [[word, beats], ...]: the first line, as text, is the hook ('Brush, brush, brush your teeth')
  const line = Array.isArray(sg.chorus) && Array.isArray(sg.chorus[0]) ? sg.chorus[0].map(w => (Array.isArray(w) ? w[0] : w)).join(' ') : sg.title;
  const hook = line.replace(/[,.!]+$/, '');
  return {
    title: `${hook}! ${sg.emoji} #shorts`.slice(0, 100),
    description: [
      `${hook}! ${sg.emoji} Sing along with Penny, Ellie and Coco from Doodle Pals.`,
      '',
      `🎯 What your child learns: ${sg.learn.join(', ')}.`,
      '',
      `🎵 Watch the full ${sg.title}: {{FULL_URL}}`,
      '',
      ...soundCredits(sounds),
      '',
      tags('shorts', sg.hashtags, 'doodlepals', HASH.song, learnTags(sg), HASH.story),
    ].join('\n'),
    tags: ['kids songs', `${sg.title.toLowerCase()}`, 'songs for toddlers', 'sing along', ...sg.learn, 'Doodle Pals', 'shorts'],
    categoryId: '10',
    madeForKids: true,
  };
}

function songMetadata(sg, sounds) {
  return {
    title: `${sg.title} ${sg.emoji} | Doodle Pals Songs for Kids`.slice(0, 100),
    description: [
      `${sg.title} ${sg.emoji} Sing and move along with Penny the Pencil, Ellie the Eraser and Coco the Crayon!`,
      '',
      `🎯 What your child learns: ${sg.learn.join(', ')}.`,
      'An original Doodle Pals song in simple English for kids aged 2–6, with the words on screen. At the end it is your turn — sing the missing words!',
      '',
      'Grown-ups: sing it together at the right moment of the day (bath time, tooth brushing, ...) — routines are easier with a song! 💛',
      '',
      ...soundCredits(sounds),
      '',
      tags(sg.hashtags, 'doodlepals', HASH.song, learnTags(sg), HASH.story),
    ].join('\n'),
    tags: ['kids songs', 'songs for toddlers', 'nursery rhymes', 'sing along', 'routine songs for kids', ...sg.learn, 'Doodle Pals'],
    categoryId: '10',
    madeForKids: true,
  };
}

function metadata(t) {
  if (t.template === 'feelings') {
    const w = t.word[0] + t.word.slice(1).toLowerCase(), lw = w.toLowerCase();
    return {
      title: `I Feel ${w}! ${t.emoji} Feelings for Kids | Can You Make a ${w} Face? #shorts`.slice(0, 100),
      description: [
        `I feel ${lw}! ${t.emoji} ${t.why} Can you make a ${lw} face? Learn feelings and emotions in simple English with the Doodle Pals.`,
        '',
        `Grown-ups: make the ${lw} face together and talk about a time you felt ${lw} — naming feelings helps little ones handle them. 💛`,
        '',
        tags(`${lw}`, 'feelings', 'emotions', 'feelingsforkids', 'learnenglish', 'kidslearning', 'toddlers', 'preschool'),
      ].join('\n'),
      tags: ['feelings for kids', 'emotions for kids', `${lw} for kids`, 'learn feelings', 'how do you feel', 'social emotional learning',
        'toddler learning', 'preschool', 'english for kids', 'Doodle Pals'],
      categoryId: '27',
      madeForKids: true,
    };
  }
  if (t.template === 'bodyparts') {
    const w = t.word[0] + t.word.slice(1).toLowerCase(), lw = w.toLowerCase();
    return {
      title: `${t.plural ? 'These Are My' : 'This Is My'} ${w}! ${t.emoji} Body Parts for Kids | Touch Your ${w}! #shorts`.slice(0, 100),
      description: [
        `${t.plural ? 'These are my' : 'This is my'} ${lw}! ${t.emoji} ${t.action} Can you touch your ${lw}? Learn body parts in simple English with the Doodle Pals.`,
        '',
        `Grown-ups: point to your own ${lw} together and say the word — little ones learn best by moving! 🙌`,
        '',
        tags(`my${lw}`, 'bodyparts', 'bodypartsforkids', 'learnenglish', 'kidslearning', 'toddlers', 'preschool', 'firstwords'),
      ].join('\n'),
      tags: ['body parts for kids', `${lw} for kids`, 'learn body parts', 'my body', 'body parts song', 'toddler learning', 'first words',
        'preschool', 'english for kids', 'Doodle Pals'],
      categoryId: '27',
      madeForKids: true,
    };
  }
  if (t.template === 'colormix') {
    const cc = n => n.toLowerCase().replace(/\b[a-z]/g, x => x.toUpperCase());
    const [A, B, C] = [cc(t.a.name), cc(t.b.name), cc(t.c.name)];
    return {
      title: `${A} + ${B} = ${C}! 🎨 Mixing Colors for Kids ${t.emoji} | Color Mixing with Coco #shorts`.slice(0, 100),
      description: [
        `What happens when we mix ${A.toLowerCase()} and ${B.toLowerCase()}? 🎨 Coco the Crayon stirs the paint… and it's ${C.toLowerCase()}, like ${t.like}! ${t.emoji}`,
        '',
        'Learn colors and color mixing in simple English with the Doodle Pals — for kids aged 2–6.',
        `Grown-ups: try it at home with paint or play-dough — mix ${A.toLowerCase()} and ${B.toLowerCase()} together! 🖌️`,
        '',
        tags('colormixing', 'mixingcolors', `learn${C}`, 'colors', 'kidsart', 'kidslearning', 'toddlers', 'learnenglish', 'preschool'),
      ].join('\n'),
      tags: ['color mixing for kids', 'mixing colors', `${A.toLowerCase()} and ${B.toLowerCase()} make ${C.toLowerCase()}`, 'learn colors', 'colors for toddlers', 'toddler learning',
        'preschool', 'english for kids', 'Doodle Pals', 'Coco the Crayon'],
      categoryId: '27',
      madeForKids: true,
    };
  }
  if (t.template === 'vehicle') {
    const w = t.word.split(' ').map(x => x[0] + x.slice(1).toLowerCase()).join(' ');
    const snd = t.sound.replace(/[!,]/g, '').split(' ').slice(0, 2).join(' ');
    return {
      title: `Who Says ${snd}? ${t.emoji} It's ${t.article === 'an' ? 'an' : 'a'} ${w}! | Vehicle Sounds for Kids #shorts`.slice(0, 100),
      description: [
        `${t.sound} Who says ${snd.toLowerCase()}? Ellie the Eraser erases the scribbles… it's ${t.article} ${w.toLowerCase()}! ${t.emoji}`,
        '',
        'Learn vehicle names and sounds in simple English with the Doodle Pals — for kids aged 2–6.',
        `Grown-ups: make the sound together — ${t.sound.toLowerCase()} 🙌`,
        '',
        tags(w, 'vehiclesounds', 'vehicles', 'carsforkids', 'kidslearning', 'toddlers', 'learnenglish', 'preschool'),
      ].join('\n'),
      tags: ['vehicle sounds for kids', `${w.toLowerCase()} for kids`, `${w.toLowerCase()} sound`, 'vehicles for toddlers', 'cars and trucks', 'toddler learning',
        'preschool', 'english for kids', 'Doodle Pals', 'Ellie the Eraser'],
      categoryId: '27',
      madeForKids: true,
    };
  }
  if (t.template === 'shadow') {
    const w = t.word.split(' ').map(x => x[0] + x.slice(1).toLowerCase()).join(' ');
    return {
      title: `Who Is Hiding? 🔦 Guess the Shadow! It's ${t.article ? t.article + ' ' : ''}${w} ${t.emoji} | Guessing Game for Kids #shorts`.slice(0, 100),
      description: [
        `Who is hiding in the shadow? 🔦 Look carefully, count 3-2-1 with Penny the Pencil… and guess! It's ${t.article ? t.article + ' ' : ''}${w.toLowerCase()} ${t.emoji}`,
        '',
        'A fun guessing game for toddlers and preschoolers: shapes, shadows and first English words.',
        'Grown-ups: pause before the reveal and let your little one shout the answer! 🙌',
        '',
        tags('guesstheshadow', 'guessinggame', w, 'kidsgames', 'firstwords', 'kidslearning', 'toddlers', 'learnenglish', 'preschool'),
      ].join('\n'),
      tags: ['guess the shadow', 'guessing game for kids', 'who is hiding', 'shadow game', `${w.toLowerCase()} for kids`, 'first words',
        'toddler learning', 'preschool', 'english for kids', 'Doodle Pals', 'Penny the Pencil'],
      categoryId: '27',
      madeForKids: true,
    };
  }
  if (t.template === 'drawalong') {
    const w = t.word[0] + t.word.slice(1).toLowerCase(), A = t.article === 'an' ? 'an' : 'a';
    return {
      title: `How to Draw ${A} ${w}! ${t.emoji} Easy Step by Step Drawing for Kids #shorts`,
      description: [
        `Let's draw ${A} ${w.toLowerCase()} ${t.emoji} with Penny the Pencil — in ${t.steps.length} easy steps! Then Coco the Crayon colours it in.`,
        '',
        ...t.steps.map((s, i) => `${i + 1}. ${s.show}`),
        '',
        `Grown-ups: grab paper and crayons and draw ${A} ${w.toLowerCase()} together with your little one! 🖍️`,
        '',
        tags(`howtodraw${w}`, 'drawingforkids', 'easydrawing', 'stepbystep', 'artforkids', 'kidslearning', 'toddlers', 'learnenglish', 'preschool'),
      ].join('\n'),
      tags: [`how to draw a ${w.toLowerCase()}`, `${w.toLowerCase()} drawing`, 'easy drawing for kids', 'drawing for kids', 'step by step drawing',
        'art for kids', 'toddler learning', 'preschool', 'english for kids', 'Doodle Pals', 'Penny the Pencil', 'Coco the Crayon'],
      categoryId: '27',
      madeForKids: true,
    };
  }
  if (t.template === 'color') {
    const color = t.word[0] + t.word.slice(1).toLowerCase();
    const thing = t.mainName[0].toUpperCase() + t.mainName.slice(1);
    const plural = /s$/.test(t.mainName); // e.g. grapes: no article
    const a1 = plural ? '' : /^[aeiou]/i.test(color) ? 'An' : 'A';
    return {
      title: `Learn the Color ${color}! ${t.emoji} ${a1 ? a1 + ' ' : ''}${color} ${thing} | Colors for Toddlers #shorts`,
      description: [
        `Coco the Crayon colours ${plural ? 'the' : /^[aeiou]/i.test(t.mainName) ? 'an' : 'a'} ${t.mainName} ${t.word.toLowerCase()}! 🖍️ ${t.extras.map(e => e[1]).join(', ')} — what else is ${t.word.toLowerCase()}? ${t.emoji}`,
        '',
        `Learn the word: ${t.word.split('').join('-')} — ${color}!`,
        'Colours in simple English for kids aged 2–6.',
        '',
        `Grown-ups: go on a colour hunt — find something ${t.word.toLowerCase()} at home together! 🔎`,
        '',
        tags(t.word, 'colors', `learn${t.word}`, 'learncolors', 'kidslearning', 'toddlers', 'learnenglish', 'preschool'),
      ].join('\n'),
      tags: ['colors for kids', `color ${t.word.toLowerCase()}`, `learn the color ${t.word.toLowerCase()}`, 'learn colors', 'colors for toddlers',
        'preschool', 'english for kids', 'kids cartoon', 'Doodle Pals', 'Coco the Crayon'],
      categoryId: '27',
      madeForKids: true,
    };
  }
  if (t.template === 'animal') {
    const animal = t.word[0] + t.word.slice(1).toLowerCase();
    const snd = t.sound.split(' ')[0].replace('!', '');
    return {
      title: `Who Says ${snd}? ${t.emoji} It's ${t.article === 'an' ? 'an' : 'a'} ${animal}! | Animal Sounds for Toddlers #shorts`,
      description: [
        `Guess the animal with Ellie the Eraser! 🩷 Who says "${t.sound}"? It's ${t.article} ${animal.toLowerCase()} ${t.emoji}`,
        '',
        `Learn the word: ${t.word.split('').join('-')} — ${animal}!`,
        'Animal names and sounds in English for kids aged 2–6.',
        '',
        `Grown-ups: make the sound together — can your little one say "${snd.toLowerCase()}"? 🐾`,
        '',
        tags(t.word, 'animalsounds', `${t.word}sound`, 'animals', 'kidslearning', 'toddlers', 'learnenglish', 'preschool'),
      ].join('\n'),
      tags: ['animal sounds for kids', `${animal.toLowerCase()} sound`, `what does the ${animal.toLowerCase()} say`, 'animals for toddlers', 'learn animals',
        'preschool', 'english for kids', 'kids cartoon', 'Doodle Pals', 'Ellie the Eraser'],
      categoryId: '27',
      madeForKids: true,
    };
  }
  if (t.template === 'abc') {
    const cap = w => w.split(/([ -])/).map(x => x[0] ? x[0] + x.slice(1).toLowerCase() : x).join('');
    const word = cap(t.word);
    return {
      title: `Letter ${t.letter} is for ${word}! ${t.emoji} | ABC for Toddlers #shorts`,
      description: [
        `Learn the letter ${t.letter} with Penny the Pencil! ✏️ Big ${t.letter}, little ${t.letter.toLowerCase()} — ${t.letter} is for ${word.toLowerCase()} ${t.emoji}`,
        '',
        `Learn the word: ${t.word.replace(/[^A-Z]/g, '').split('').join('-')} — ${word}!`,
        'The English alphabet for kids aged 2–6, one letter at a time.',
        '',
        `Grown-ups: what else starts with ${t.letter}? Look around the room together! 🔎`,
        '',
        tags(`letter${t.letter}`, 'abc', t.word, 'phonics', 'alphabet', 'kidslearning', 'toddlers', 'learnenglish', 'preschool'),
      ].join('\n'),
      tags: ['abc for kids', `letter ${t.letter}`, `${t.letter} is for ${word.toLowerCase()}`, 'alphabet for toddlers', 'learn the alphabet', 'phonics',
        'preschool', 'english for kids', 'kids cartoon', 'Doodle Pals', 'Penny the Pencil'],
      categoryId: '27',
      madeForKids: true,
    };
  }
  if (t.template === 'count') {
    const word = t.word[0] + t.word.slice(1).toLowerCase();
    const things = t.objectName.toLowerCase();
    return {
      title: `Let's Count to ${word}! ${t.n} ${things[0].toUpperCase() + things.slice(1)} ${t.emoji} | Numbers for Toddlers #shorts`,
      description: [
        `Count along with Penny the Pencil! ✏️ Today we draw the number ${t.n} and count ${t.n} ${things} ${t.emoji}`,
        '',
        `Learn the word: ${t.word.split('').join('-')} — ${word}!`,
        'Simple numbers and English words for kids aged 2–6.',
        '',
        `Grown-ups: count with your little one on your fingers — can they count to ${t.word.toLowerCase()}? 🖐️`,
        '',
        tags(`number${t.n}`, 'counting', `countto${t.n}`, 'numbers', 'kidslearning', 'toddlers', 'learnenglish', 'preschool'),
      ].join('\n'),
      tags: ['numbers for kids', `number ${t.n}`, `count to ${t.n}`, 'counting for toddlers', 'learn numbers', 'toddler learning',
        'preschool', 'english for kids', 'kids cartoon', 'Doodle Pals', 'Penny the Pencil'],
      categoryId: '27',
      madeForKids: true,
    };
  }
  const shape = t.shape[0] + t.shape.slice(1).toLowerCase();
  const thing = t.becomes[0] + t.becomes.slice(1).toLowerCase();
  const an = w => (/^[AEIOU]/i.test(w) ? 'an' : 'a');
  return {
    title: `Let's Draw ${an(shape)} ${shape}! It Becomes ${t.article} ${thing} ${t.emoji} | Shapes for Toddlers #shorts`,
    description: [
      `Draw along with Penny the Pencil! ✏️ Today we draw ${an(shape)} ${shape.toUpperCase()} and it turns into ${t.article} ${thing.toLowerCase()} ${t.emoji}`,
      '',
      `Learn the word: ${t.shape.split('').join('-')} — ${shape}!`,
      'Simple English words and shapes for kids aged 2–6.',
      '',
      'Grown-ups: grab a crayon and ask your little one — can YOU draw one too? 🖍️',
      '',
      tags(t.shape, 'shapes', `howtodraw${t.becomes}`, 'drawingforkids', 'kidslearning', 'toddlers', 'learnenglish', 'preschool'),
    ].join('\n'),
    tags: ['shapes for kids', `${shape.toLowerCase()} for kids`, `how to draw a ${thing.toLowerCase()}`, 'learn shapes', 'toddler learning',
      'preschool', 'english for kids', 'drawing for kids', 'kids cartoon', 'Doodle Pals', 'Penny the Pencil'],
    categoryId: '27', // Education
    madeForKids: true,
  };
}

(async () => {
  const { picked, used, left } = pickTopics();
  if (picked.length < COUNT) console.log(`[topics] only ${picked.length} unused Short topics left — add new ones to topics.js`);
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
  const batch = [];
  // end card (bye bye + like & subscribe for grown-ups), rendered once per orientation and appended to every video
  const outro = { portrait: path.join(OUT, 'outro-portrait.tmp.mp4'), landscape: path.join(OUT, 'outro-landscape.tmp.mp4') };
  if (!a.includes('--no-outro')) for (const o of Object.keys(outro)) await renderOutro(o, outro[o], { browser });
  const withOutro = (mp4, o) => { if (!a.includes('--no-outro')) appendOutro(mp4, outro[o]); };
  // one Short (portrait) with music + narration; returns its captions and length (no end card)
  async function renderShort(t, mp4) {
    const wav = mp4.replace(/\.mp4$/, '.wav');
    const tlFile = mp4.replace(/\.mp4$/, '.timeline.json');
    fs.writeFileSync(tlFile, JSON.stringify(await getTimeline(sceneFor(t), t.id, browser)));
    const seed = [...(DATE + t.id)].reduce((h, c) => (h * 31 + c.charCodeAt(0)) >>> 0, 7);
    execFileSync('python3', [path.join(__dirname, 'audio', 'music.py'), wav, tlFile, String(seed)]);
    let subs = [];
    if (process.env.NARRATION !== '0') { // friendly narrator over the music (Kokoro TTS)
      const topicFile = mp4.replace(/\.mp4$/, '.topic.json');
      fs.writeFileSync(topicFile, JSON.stringify({ template: t.template || 'draw-shape', shape: t.shape, becomes: t.becomes, article: t.article, n: t.n, word: t.word, objectName: t.objectName, letter: t.letter, sound: t.sound, mainName: t.mainName, extras: t.extras, steps: t.steps, extra: t.extra, a: t.a, b: t.b, c: t.c, like: t.like, plural: t.plural, action: t.action, why: t.why }));
      execFileSync('python3', [path.join(__dirname, 'audio', 'narration.py'), wav, tlFile, topicFile, wav,
        '--voice', process.env.NARRATOR_VOICE || 'af_heart'], { stdio: 'inherit' });
      fs.rmSync(topicFile);
      if (fs.existsSync(wav + '.subs.json')) { subs = JSON.parse(fs.readFileSync(wav + '.subs.json', 'utf8')); fs.rmSync(wav + '.subs.json'); }
    }
    const { timeline: rtl } = await renderTopic({ scene: sceneFor(t), topic: t.id, out: mp4, audio: wav, browser });
    fs.rmSync(wav); fs.rmSync(tlFile);
    return { subs, len: rtl.end || 20 };
  }

  for (const [i, t] of picked.entries()) {
    const mp4 = path.join(OUT, `${t.id}.mp4`);
    const t0 = Date.now();
    const { subs, len } = await renderShort(t, mp4);
    writeSrt(mp4.replace(/\.mp4$/, '.srt'), withOutroSubs(subs, len));
    withOutro(mp4, 'portrait');
    console.log(`[${i + 1}/${picked.length}] ${t.id} (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
    batch.push({ id: t.id, file: path.basename(mp4), captions: path.basename(mp4).replace(/\.mp4$/, '.srt'), ...metadata(t) });
    used[t.id] = DATE;
  }
  // long (16:9) episodes: the next --episodes (default 2) episode scripts not yet used
  const EPISODES = a.includes('--no-episode') ? 0 : Number(flag('--episodes', 1));
  const epDir = path.join(__dirname, 'episodes');
  for (let e = 0; e < EPISODES; e++) {
    const dir = epDir;
    // core learning topics first (they get the views: ABC, numbers, shapes, animals); softer series wait
    const rank = f => { const ser = JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8')).series || ''; const k = SERIES_RANK.findIndex(r => ser.startsWith(r)); return k < 0 ? 50 : k; };
    const next = fs.readdirSync(dir).filter(f => f.endsWith('.json') && !used['episode:' + f.replace(/\.json$/, '')])
      .sort((x, y) => rank(x) - rank(y) || x.localeCompare(y))[0];
    if (next) {
      const ep = JSON.parse(fs.readFileSync(path.join(dir, next), 'utf8'));
      const mp4 = path.join(OUT, `episode-${ep.id}.mp4`);
      const t0 = Date.now();
      const tl = await buildEpisode(path.join(dir, next), mp4, { browser });
      const lines = tl.beats.flatMap(b => b.lines).filter(l => l.who !== 'pause' && l.text).map(l => ({ text: l.text, start: l.start, end: l.start + l.dur }));
      writeSrt(mp4.replace(/\.mp4$/, '.srt'), withOutroSubs(lines, tl.duration));
      fs.rmSync(mp4.replace(/\.mp4$/, '') + '.work', { recursive: true, force: true });
      withOutro(mp4, 'landscape');
      await renderThumbnail(ep, mp4.replace(/\.mp4$/, '.jpg'), browser);
      console.log(`[episode] ${ep.id} ${tl.duration.toFixed(0)}s (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
      batch.push({ id: `episode-${ep.id}`, file: path.basename(mp4), captions: path.basename(mp4).replace(/\.mp4$/, '.srt'), thumbnail: path.basename(mp4).replace(/\.mp4$/, '.jpg'), long: true, ...episodeMetadata(ep) });
      used['episode:' + ep.id] = DATE;
    } else { console.log('[episode] no unused episode script left — write a new one in episodes/'); break; }
  }
  // ONE long video a day (owner's choice), rotating song -> trip -> Doodle Town episode: in 'auto' mode the kind
  // that has waited longest goes next (a kind with no unused script left is skipped). Doodle Town starts 2026-12-02.
  const TRIPS = flag('--trips', '0'), tripDir = path.join(__dirname, 'trips');
  const SERIES_START = '2026-12-02', today = DATE.slice(0, 10);
  // a vertical Short from each new trip film / Doodle Town episode (hook + the first part after the theme song)
  async function episodeShort(file, ep, kind) {
    const mp4 = path.join(OUT, `short-${ep.id}.mp4`), t0 = Date.now();
    const tl = await buildEpisode(file, mp4, { browser, short: true });
    const subs = [];
    let o = 0;
    for (const [f, e] of tl.segs) {
      for (const l of tl.beats.flatMap(b => b.lines)) if (l.who !== 'pause' && l.text && l.start >= f - 0.01 && l.start < e) subs.push({ text: l.text, start: o + l.start - f, end: o + Math.min(e, l.start + l.dur) - f });
      o += e - f;
    }
    writeSrt(mp4.replace(/\.mp4$/, '.srt'), subs);
    fs.rmSync(mp4.replace(/\.mp4$/, '') + '.work', { recursive: true, force: true });
    console.log(`[short] ${ep.id} ${tl.duration.toFixed(0)}s (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
    batch.push({ id: 'short-' + ep.id, file: path.basename(mp4), captions: path.basename(mp4).replace(/\.mp4$/, '.srt'), long: false, fullOf: ep.id, ...episodeShortMetadata(ep, tl.sounds, kind) });
  }
  // long episodes should run 12-15 minutes (owner's choice: parents leave one video playing)
  const tooShort = (tag, id, d) => { if (d < 720 || d > 890) console.log(`[${tag}] WARNING ${id} is ${(d / 60).toFixed(1)} min, outside 12-15 min`); };
  const lastOf = pre => Object.entries(used).filter(([k]) => k.startsWith(pre)).map(([, d]) => d).sort().pop() || '';
  // used on this same date counts as free, so a re-render of today (e.g. after a fix) makes the same video again
  const usedBefore = k => used[k] && String(used[k]).slice(0, 10) !== DATE;
  const unusedIn = (dir, pre) => fs.existsSync(dir) ? fs.readdirSync(dir).filter(f => f.endsWith('.json') && !usedBefore(pre + JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8')).id)).sort() : [];
  // since 2026-12-28 (owner's choice): ONE new long episode a day, 12-15 minutes, rotating Mama & Milo -> trip -> Doodle Town.
  // Songs are too short for that, so they are no longer in the auto rotation (make one with an explicit --songs N).
  const kinds = [['home', 'home:', 'home'], ['trip', 'trip:', 'trips'], ['series', 'series:', 'series']]
    .filter(([k]) => k !== 'series' || today >= SERIES_START)
    .map(([k, pre, dir]) => ({ k, last: lastOf(pre).slice(0, 10), left: unusedIn(path.join(__dirname, dir), pre).length }));
  const madeToday = kinds.some(x => x.last === today);
  const autoKind = madeToday ? null : (kinds.filter(x => x.left).sort((a, b) => (a.last || '0').localeCompare(b.last || '0'))[0] || {}).k;
  console.log('[daily] long-video rotation:', kinds.map(x => `${x.k} last=${x.last || 'never'} left=${x.left}`).join(', '), '->', autoKind || 'none');
  const tripDue = TRIPS === 'auto' ? (autoKind === 'trip' ? 1 : 0) : Number(TRIPS) || 0;
  for (let k = 0; k < tripDue; k++) {
    const next = fs.existsSync(tripDir) && fs.readdirSync(tripDir).filter(f => f.endsWith('.json') && !usedBefore('trip:' + JSON.parse(fs.readFileSync(path.join(tripDir, f), 'utf8')).id)).sort()[0];
    if (!next) { console.log('[trip] no unused trip script left — write a new one in trips/'); break; }
    const ep = JSON.parse(fs.readFileSync(path.join(tripDir, next), 'utf8'));
    const mp4 = path.join(OUT, `${ep.id}.mp4`), t0 = Date.now();
    const tl = await buildEpisode(path.join(tripDir, next), mp4, { browser });
    const lines = tl.beats.flatMap(b => b.lines).filter(l => l.who !== 'pause' && l.text).map(l => ({ text: l.text, start: l.start, end: l.start + l.dur }));
    writeSrt(mp4.replace(/\.mp4$/, '.srt'), withOutroSubs(lines, tl.duration));
    fs.rmSync(mp4.replace(/\.mp4$/, '') + '.work', { recursive: true, force: true });
    withOutro(mp4, 'landscape');
    await renderThumbnail(ep, mp4.replace(/\.mp4$/, '.jpg'), browser);
    tooShort('trip', ep.id, tl.duration); console.log(`[trip] ${ep.id} ${tl.duration.toFixed(0)}s (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
    batch.push({ id: ep.id, file: path.basename(mp4), captions: path.basename(mp4).replace(/\.mp4$/, '.srt'), thumbnail: path.basename(mp4).replace(/\.mp4$/, '.jpg'), long: true, ...tripMetadata(ep, tl.sounds) });
    used['trip:' + ep.id] = DATE;
    try { await episodeShort(path.join(tripDir, next), ep, 'trip'); } catch (e) { console.log('[short] failed, the long video is kept:', e.message); }
  }
  // song (16:9): '--songs auto' makes one every 2 days, on the days without a trip film (the owner's choice)
  const SONGS = flag('--songs', '0'), songDir = path.join(__dirname, 'songs'), shortQueue = [];
  const songDue = SONGS === 'auto' ? (autoKind === 'song' ? 1 : 0) : Number(SONGS) || 0;
  for (let k = 0; k < songDue; k++) {
    const next = fs.existsSync(songDir) && fs.readdirSync(songDir).filter(f => f.endsWith('.json') && !usedBefore('song:' + JSON.parse(fs.readFileSync(path.join(songDir, f), 'utf8')).id)).sort()[0];
    if (!next) { console.log('[song] no unused song left — write a new one in songs/'); break; }
    const sg = JSON.parse(fs.readFileSync(path.join(songDir, next), 'utf8'));
    const mp4 = path.join(OUT, `${sg.id}.mp4`), t0 = Date.now();
    const tl = await buildSong(path.join(songDir, next), mp4, { browser });
    // captions: one per sung line (the child's missing words included) and the spoken lines
    const lines = [];
    for (const sec of tl.sections) for (let li = 0; li < (sec.lines || []).length; li++) {
      const ws = tl.words.filter(w => w.section === tl.sections.indexOf(sec) && w.line === tl.sections.indexOf(sec) * 10 + li);
      if (ws.length) lines.push({ text: ws.map(w => w.text).join(' '), start: ws[0].start, end: ws[ws.length - 1].start + ws[ws.length - 1].dur });
    }
    for (const t of tl.talks) lines.push({ text: t.text, start: t.start, end: t.start + t.dur });
    writeSrt(mp4.replace(/\.mp4$/, '.srt'), withOutroSubs(lines.sort((a, b) => a.start - b.start), tl.duration));
    fs.rmSync(mp4.replace(/\.mp4$/, '') + '.work', { recursive: true, force: true });
    withOutro(mp4, 'landscape');
    await renderThumbnail(sg, mp4.replace(/\.mp4$/, '.jpg'), browser);
    console.log(`[song] ${sg.id} ${tl.duration.toFixed(0)}s (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
    batch.push({ id: sg.id, file: path.basename(mp4), captions: path.basename(mp4).replace(/\.mp4$/, '.srt'), thumbnail: path.basename(mp4).replace(/\.mp4$/, '.jpg'), long: true, ...songMetadata(sg, tl.sounds) });
    used['song:' + sg.id] = DATE;
    shortQueue.push(sg.id);
  }
  // a vertical Short from the start of each new song (the owner's choice, 2026-12-01): it sends Shorts viewers to the
  // full song. '--short-of <song id>' makes one for an older, already published song ('--full-url' = its YouTube link).
  if (flag('--short-of', '')) shortQueue.push(flag('--short-of', ''));
  for (const id of shortQueue) {
    const file = fs.readdirSync(songDir).filter(f => f.endsWith('.json')).find(f => JSON.parse(fs.readFileSync(path.join(songDir, f), 'utf8')).id === id);
    if (!file) {  // '--short-of' may also name a trip film or a Doodle Town episode
      const hit = [['trip', tripDir], ['series', path.join(__dirname, 'series')]].flatMap(([kind, dir]) => fs.existsSync(dir) ? fs.readdirSync(dir).filter(f => f.endsWith('.json')).map(f => ({ kind, f: path.join(dir, f) })) : [])
        .find(x => JSON.parse(fs.readFileSync(x.f, 'utf8')).id === id);
      if (!hit) { console.log('[short] no song, trip or episode with id', id); continue; }
      try {
        await episodeShort(hit.f, JSON.parse(fs.readFileSync(hit.f, 'utf8')), hit.kind);
        const e = batch[batch.length - 1];
        if (flag('--full-url', '') && e.id === 'short-' + id) e.description = e.description.replace('{{FULL_URL}}', flag('--full-url', ''));
      } catch (e) { console.log('[short] failed:', e.message); }
      continue;
    }
    const sg = JSON.parse(fs.readFileSync(path.join(songDir, file), 'utf8'));
    const mp4 = path.join(OUT, `short-${sg.id}.mp4`), t0 = Date.now();
    let tl; try { tl = await buildSong(path.join(songDir, file), mp4, { browser, short: true }); } catch (e) { console.log('[short] failed, the long video is kept:', e.message); continue; }
    const lines = [];
    for (const sec of tl.sections) for (let li = 0; li < (sec.lines || []).length; li++) {
      const ws = tl.words.filter(w => w.section === tl.sections.indexOf(sec) && w.line === tl.sections.indexOf(sec) * 10 + li);
      if (ws.length && ws[0].start < tl.duration) lines.push({ text: ws.map(w => w.text).join(' '), start: ws[0].start, end: Math.min(tl.duration, ws[ws.length - 1].start + ws[ws.length - 1].dur) });
    }
    for (const t of tl.talks) if (t.start < tl.duration - 0.5) lines.push({ text: t.text, start: t.start, end: Math.min(tl.duration, t.start + t.dur) });
    writeSrt(mp4.replace(/\.mp4$/, '.srt'), lines.sort((a, b) => a.start - b.start));
    fs.rmSync(mp4.replace(/\.mp4$/, '') + '.work', { recursive: true, force: true });
    console.log(`[short] ${sg.id} ${tl.duration.toFixed(0)}s (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
    const meta = songShortMetadata(sg, tl.sounds);
    if (flag('--full-url', '') && id === flag('--short-of', '')) meta.description = meta.description.replace('{{FULL_URL}}', flag('--full-url', ''));
    batch.push({ id: 'short-' + sg.id, file: path.basename(mp4), captions: path.basename(mp4).replace(/\.mp4$/, '.srt'), long: false, fullOf: sg.id, ...meta });
  }
  // Doodle Town (16:9 cartoon series, every 3rd day): the eight friends in their town, one small problem per episode
  const SERIES = flag('--series', '0'), seriesDir = path.join(__dirname, 'series');
  const seriesDue = SERIES === 'auto' ? (autoKind === 'series' ? 1 : 0) : Number(SERIES) || 0;
  for (let k = 0; k < seriesDue; k++) {
    const next = unusedIn(seriesDir, 'series:')[0];
    if (!next) { console.log('[series] no unused Doodle Town episode left — write a new one in series/'); break; }
    const ep = JSON.parse(fs.readFileSync(path.join(seriesDir, next), 'utf8'));
    const mp4 = path.join(OUT, `${ep.id}.mp4`), t0 = Date.now();
    const tl = await buildEpisode(path.join(seriesDir, next), mp4, { browser });
    const lines = tl.beats.flatMap(b => b.lines).filter(l => l.who !== 'pause' && l.text).map(l => ({ text: l.text, start: l.start, end: l.start + l.dur }));
    writeSrt(mp4.replace(/\.mp4$/, '.srt'), withOutroSubs(lines, tl.duration));
    fs.rmSync(mp4.replace(/\.mp4$/, '') + '.work', { recursive: true, force: true });
    withOutro(mp4, 'landscape');
    await renderThumbnail(ep, mp4.replace(/\.mp4$/, '.jpg'), browser);
    tooShort('series', ep.id, tl.duration); console.log(`[series] ${ep.id} ${tl.duration.toFixed(0)}s (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
    batch.push({ id: ep.id, file: path.basename(mp4), captions: path.basename(mp4).replace(/\.mp4$/, '.srt'), thumbnail: path.basename(mp4).replace(/\.mp4$/, '.jpg'), long: true, ...seriesMetadata(ep, tl.sounds) });
    used['series:' + ep.id] = DATE;
    try { await episodeShort(path.join(seriesDir, next), ep, 'series'); } catch (e) { console.log('[short] failed, the long video is kept:', e.message); }
  }
  // Mama & Milo (in the long-video rotation): episodes about home and the world outside
  const HOME = flag('--home', '0'), homeDir = path.join(__dirname, 'home');
  const homeDue = HOME === 'auto' ? (autoKind === 'home' ? 1 : 0) : Number(HOME) || 0;
  for (let k = 0; k < homeDue; k++) {
    const next = unusedIn(homeDir, 'home:')[0];
    if (!next) { console.log('[home] no unused Mama & Milo episode left — write a new one in home/'); break; }
    const ep = JSON.parse(fs.readFileSync(path.join(homeDir, next), 'utf8'));
    const mp4 = path.join(OUT, `${ep.id}.mp4`), t0 = Date.now();
    const tl = await buildEpisode(path.join(homeDir, next), mp4, { browser });
    const lines = tl.beats.flatMap(b => b.lines).filter(l => l.who !== 'pause' && l.text).map(l => ({ text: l.text, start: l.start, end: l.start + l.dur }));
    writeSrt(mp4.replace(/\.mp4$/, '.srt'), withOutroSubs(lines, tl.duration));
    fs.rmSync(mp4.replace(/\.mp4$/, '') + '.work', { recursive: true, force: true });
    withOutro(mp4, 'landscape');
    await renderThumbnail(ep, mp4.replace(/\.mp4$/, '.jpg'), browser);
    tooShort('home', ep.id, tl.duration); console.log(`[home] ${ep.id} ${tl.duration.toFixed(0)}s (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
    batch.push({ id: ep.id, file: path.basename(mp4), captions: path.basename(mp4).replace(/\.mp4$/, '.srt'), thumbnail: path.basename(mp4).replace(/\.mp4$/, '.jpg'), long: true, ...homeMetadata(ep, tl.sounds) });
    used['home:' + ep.id] = DATE;
    try { await episodeShort(path.join(homeDir, next), ep, 'home'); } catch (e) { console.log('[short] failed, the long video is kept:', e.message); }
  }
  // marble race Short (every day, the owner's choice 2026-12-12): the next model never used before
  const MARB = flag('--marbles', '0');
  const marbleDue = MARB === 'auto' ? 1 : Number(MARB) || 0;
  const marbleFree = () => MARBLE_MODELS.filter(m => !usedBefore('marble:' + m.id));
  for (let k = 0; k < marbleDue; k++) {
    let done = false;
    for (const model of marbleFree().filter(m => !batch.some(v => v.id === m.id))) {
      const mp4 = path.join(OUT, `${model.id}.mp4`), t0 = Date.now();
      try {
        const r = await buildMarble(model.id, mp4, { browser });
        writeSrt(mp4.replace(/\.mp4$/, '.srt'), r.subs);
        console.log(`[marble] ${model.id} ${r.tl.duration.toFixed(0)}s, ${r.tl.winner} wins (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
        batch.push({ id: model.id, file: path.basename(mp4), captions: path.basename(mp4).replace(/\.mp4$/, '.srt'), long: false, ...marbleMetadata(model, r.tl, r.sounds) });
        used['marble:' + model.id] = DATE;
        done = true; break;
      } catch (e) { console.log('[marble] failed, trying the next model:', model.id, e.message); }
    }
    if (!done) { console.log('[marble] no unused marble model left — add new ones to marble/models.js'); break; }
  }
  // marble race compilation (16:9, ~5 min): once 10 published races are not in a compilation yet
  const MIX_N = 10, MARBLE_MIX = flag('--marble-mix', '0');
  const notMixed = MARBLE_MODELS.filter(m => usedBefore('marble:' + m.id) && !used['marblemix:' + m.id]).map(m => m.id);
  if ((MARBLE_MIX === 'auto' && notMixed.length >= MIX_N) || Number(MARBLE_MIX) > 0) {
    const ids = notMixed.slice(0, MIX_N), t0 = Date.now();
    if (ids.length >= 3) {
      try {
        const mix = await buildMarbleMix({ ids, DATE, OUT, browser, outroMp4: a.includes('--no-outro') ? null : outro.landscape, outroSubs: OUTRO_SUBS });
        writeSrt(path.join(OUT, mix.id + '.srt'), mix.subs);
        await renderThumbnail({ id: mix.id, title: 'Who Wins? Marble Race!', learn: ['colors', 'shapes'] }, path.join(OUT, mix.id + '.jpg'), browser);
        const sounds = [...new Map(mix.races.flatMap(r => r.sounds).map(x => [x.name, x])).values()];
        batch.push({ id: mix.id, file: mix.id + '.mp4', captions: mix.id + '.srt', thumbnail: mix.id + '.jpg', long: true, ...marbleMixMetadata(mix, sounds) });
        for (const id of ids) used['marblemix:' + id] = DATE;
        console.log(`[marblemix] ${mix.id}: ${ids.length} races, ${mix.duration.toFixed(0)}s (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
      } catch (e) { console.log('[marblemix] failed, the rest of the batch is kept:', e.message); }
    }
  }
  left.marble = marbleFree().filter(m => !batch.some(v => v.id === m.id)).length;
  // compilation videos (16:9) made of already-published Shorts of one category
  const COMPS = Number(flag('--compilations', 1));
  for (let c = 0; c < COMPS; c++) {
    const pick = pickCompilation(used, DATE) || pickFreshCompilation(used);
    if (!pick) { console.log('[mix] no topics left for a compilation'); break; }
    if (pick.fresh) console.log(`[mix] not enough published Shorts: ${pick.topics.length} new ${pick.key} topics go straight into the long video`);
    const t0 = Date.now();
    const v = await buildCompilation({ pick, DATE: c ? `${DATE}-${c + 1}` : DATE, OUT, browser, renderShort,
      outroMp4: a.includes('--no-outro') ? null : outro.landscape, outroSubs: OUTRO_SUBS });
    const { subs, compiled, ...meta } = v;
    writeSrt(path.join(OUT, v.id + '.srt'), subs);
    batch.push({ ...meta, captions: v.id + '.srt' });
    for (const id of compiled) { used['mix:' + id] = DATE; if (pick.fresh) used[id] = DATE; } // fresh topics never become Shorts later
    console.log(`[mix] ${v.id}: ${compiled.length} segments (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
  }
  // evening slot: a calm ~14 min bedtime (15 min YouTube upload limit) lullaby video (published with the morning batch)
  for (let k = 0; k < Number(flag('--bedtime', 0)); k++) {
    const t0 = Date.now();
    const { subjects, subs, video } = await buildBedtime({ used, DATE: k ? `${DATE}-${k + 1}` : DATE, OUT, browser, minutes: Number(flag('--bedtime-minutes', 14)) });
    writeSrt(path.join(OUT, video.id + '.srt'), subs);
    batch.push({ ...video, captions: video.id + '.srt' });
    for (const id of subjects) used['bed:' + id] = DATE;
    console.log(`[bedtime] ${video.id}: ${subjects.join(', ')} (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
  }
  const episodesLeft = fs.readdirSync(epDir).filter(f => f.endsWith('.json') && !used['episode:' + f.replace(/\.json$/, '')]).length;
  await browser.close();
  for (const f of Object.values(outro)) fs.rmSync(f, { force: true });
  for (const k of Object.keys(left)) if (k !== 'marble') left[k] = TOPICS.filter(t => (t.template || 'draw-shape') === k && !used[t.id]).length;
  fs.writeFileSync(path.join(OUT, 'batch.json'), JSON.stringify({ date: DATE, videos: batch, topicsLeft: left, episodesLeft }, null, 2));
  fs.mkdirSync(path.dirname(STATE), { recursive: true });
  fs.writeFileSync(STATE, JSON.stringify(used, null, 2) + '\n');
  console.log('batch ready:', OUT);
})().catch(e => { console.error(e); process.exit(1); });
