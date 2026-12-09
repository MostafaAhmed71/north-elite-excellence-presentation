// shared paths for the test scripts (Linux sandbox + Windows/Antigravity)
const fs = require('fs'), path = require('path'), url = require('url');
const DECK = process.env.DECK || (fs.existsSync(path.join(__dirname, 'deck')) ? path.join(__dirname, 'deck') : path.dirname(__dirname));
const CHROME = fs.existsSync('/usr/bin/google-chrome') ? '/usr/bin/google-chrome' : undefined; // undefined = Playwright bundled Chromium
fs.mkdirSync(path.join(__dirname, 'shots'), { recursive: true });
module.exports = { deckURL: f => url.pathToFileURL(path.join(DECK, f)).href, CHROME, SHOTS: path.join(__dirname, 'shots') };
