# V73.1 deploy notes
Same as V73/V72: push the folder to GitHub, Pages serves index.html. Cache name is now `cp-v731` (installed PWAs refresh once online; hard refresh once if an old tab is open).
Files: index.html, sw.js, manifest.webmanifest, icons/. New localStorage key `cp_v731`; all older keys are untouched, so existing saves load.
Local test: `python3 -m http.server 8765` then open http://localhost:8765/index.html (service workers need http, not file://).

---

# V73 deploy notes
Same as V72: push the folder to GitHub, Pages serves index.html. Cache name is cp-v73; hard refresh once if an old tab is open.

---

# DEPLOY - V72
Same as V71: serve the folder as static files (GitHub Pages workflow in `.github/workflows/pages.yml`, or `./deploy.sh`).
Files: index.html, sw.js (cache `cp-v72`), manifest.webmanifest, icons/, .nojekyll, .github/. Bumping the cache name makes installed PWAs refresh once online.
Local test: `python3 -m http.server 8765` then open http://localhost:8765/index.html (service workers need http, not file://).
The optional `tests/` folder holds the Playwright scripts used for V72 (Python + Chromium); it is not needed to run the game.

# World of Cricket — Ascension V71 — deploy to GitHub Pages

## Easiest (phone or browser, no tools)
1. GitHub > New repository (e.g. `cricket-ascension`), Public.
2. Add file > Upload files: `index.html`, `sw.js`, `manifest.webmanifest`, `.nojekyll`, and the `icons` folder. Commit.
3. Settings > Pages > Source: **Deploy from a branch** > `main` / `(root)` > Save.
4. After ~1 minute open `https://<your-username>.github.io/cricket-ascension/`.

## Optional: auto-deploy on every push
Upload `.github/workflows/pages.yml` too (works best from a computer/git).
Then Settings > Pages > Source: **GitHub Actions**. Every push to `main` redeploys.

## Install / offline
Open the site once online, Chrome menu > Install app / Add to Home screen, then it plays offline.

## Updating
Bump `V` in sw.js (now `cp-v71`) whenever files change; players get an "Update ready" prompt.

## Changelog V71 (GAMEPLAY & REALISM)
- New isolated patch `<script id="v71">` after the V70 patch (settings in `cp_v71`; cp_v62_players and cp_v64..cp_v70 are untouched). sw.js cache is `cp-v71`; manifest orientation is now `any`.
- Four tiny engine hooks (search `V71` hooks in README): `CP.Field.lastRes`, `CP.Field.moveHook`, `V35.fieldPose`, `V35.stadium71`; each falls back to V70 behaviour if the patch is absent.

## Changelog V70 (MATCH FEEL)
- New patch layer `<script id="v70">` after v69, every feature wrapped in safe(). Settings in `cp_v70`; earlier saves are untouched.
- Bowling changes (you bat): phase/pitch suitability, per-bowler form, over quota, rest after a 14+ run over, NEW BOWLER banner.
- Settled-batter eye, dot-ball pressure, pitch map, bounce ripple, impact FX, pressure/last-over vignette, 50/100/150/200 celebrations.
- sw.js cache is `cp-v70`.

## Changelog V69 PART A (PER-GROUND STADIUM ART, CROWD REACTIONS, PREVIEW, GROUND CARD)
- New patch layer `<script id="v66">` after v65, every feature wrapped in safe(). Settings in `cp_v66`; cp_v62_players, cp_v64 and cp_v65 are untouched.
- Version labels fixed: title, boot text, CP.VER and menu text all say V69; sw.js cache is `cp-v66`.
- Stands: aisles, tier-lip shadows, rear parapet, deeper bowl shading (MCG, Chinnaswamy), a second row of sponsor boards in each ground's own words, hung banners, and shirts with solid / hoop / stripe patterns in the ground's colours.
- Per-ground signatures: Wankhede tricolour bunting, Chepauk palm line, Chinnaswamy red roof glow, Modi long roof band, Jaitley fort arches and battlements, Rajiv Gandhi boulders, Lord's striped awnings, Newlands trees, Dubai steel arches, Gaddafi minarets and pointed arches, Ekana domes, Sawai Mansingh pink arches and chhatri domes, Eden dew shine.
- Floodlights get a lamp grid and a night halo. Outfield gets a ground-toned edge shade, dew shine or damp puddles where the ground uses them.
- Live (MEDIUM and HIGH only): cloud shadows on the outfield, dusk horizon bloom, crowd reactions (six = arms up, wicket = camera flash burst on HIGH, dot ball = soft groan).
- STADIUM PREVIEW: stills of all 15 grounds with a DAY / DUSK / NIGHT switch. Open it from the stadium picker (PREVIEW button) or from Settings.
- Ground card shown for about 1.7 seconds when a match starts (name, city, pitch, weather, time of day). Can be turned off in Settings.
- Settings: the existing AUTO / LOW / MEDIUM / HIGH control is now titled GRAPHICS DETAIL with a one-line explanation, and AUTO shows the level it is running at. LOW bakes everything once and skips all live effects.
- AUTO PLAY (all modes): an AUTO button next to pause during any match. When on, the game picks shots and swings with a small human-style timing spread, takes runs, and sets line, length, type and pace when you bowl, so the score builds by itself. It switches off when a new match starts. Works in quick, chase, super over, practice, IPL and player vs player (in PvP it bats for the batter).
## Changelog V69 PART B (GAMEPLAY)
- Fielding is tracked for real: catches, drops, run-outs and boundary saves are counted per fielder and kept in `cp_v66`. A bold CATCH / DROPPED / RUN OUT / SAVE banner shows in the match. The Fielding stat on the player card now moves with real career fielding, and the card shows a CT / RO / SAVES / DROPS line.
- Bowlers: every AI bowler now has a name, a type (PACE, SWING, SEAM, SPIN, MYSTERY) and pace / swing / bounce / spin / accuracy ratings. Bowlers rotate and are chosen by phase (swing and seam early, spin in the middle, pace and mystery at the death).
- New BOWLERS & FIELDERS screen (home button): leaderboards by wickets, economy, dot % and fielding, bowler cards (tap a row), and its own CLEAR DATA button.
- Bowler, pitch and wear change the ball: type sets line, length and speed; GREEN adds swing and seam, DUSTY and SLOW help spin, BOUNCY adds bounce; wear grows through the innings. Added YORKER, BOUNCER, SLOWER BALL, GOOGLY and ARM BALL.
- AI captain: field changes with powerplay, middle overs and death, with the bowler type, a hot batter and a high required rate. After a boundary the captain puts a fielder out on that side and the bowler is more likely to vary.
- Batting feel: a big EARLY / GOOD / PERFECT / LATE label on every swing, power now scales with timing, toe-end mishits go in the air and can be caught (MISHIT / SKIED banners), and a camera punch-in on PERFECT contact. V65 poses are unchanged.
- Replays: a short automatic replay after a wicket. Both the wicket replay and the perfect-contact punch can be turned off in Settings.
- Difficulty: EASY to GOD now change AI bowling accuracy, variation frequency, fielder reaction speed and how active the captain is.
- QUICK NET (home button): practice against one chosen bowler type (fast, swing, seam, spin, mystery) with the ground's pitch. Nothing is saved to your career.
- CARD PACKS (home button): frames and card art unlock by themselves from 50s, 100s, sixes, catches and run-outs. Equip one and it shows on every player card.
- Not done in this build: fielder run-up, chase and dive animations, throws to the correct end for run-outs, and new ball bounce physics.

## Changelog V65 (STADIUM LIGHT + CROWD, BATTING FEEL, COLLECTIBLE CARD, CLEAR DATA)
- Stadiums: every ground gets a home-team coloured block and hanging tifo banners (placed from the ground's own colours, kept off the scoreboard sector), a rope in the ground's colour, soft light in the centre of the outfield, stand shadows on the grass by day, bowler footmark wear. Live layer: crowd wave and phone flashes after fours, sixes and wickets, floodlight rays at night, glare by day, drifting high clouds. Crowd effects and rays need GRAPHICS MEDIUM/HIGH (existing AUTO/LOW/MEDIUM/HIGH setting); CROWD FX can be switched off in Settings. Sightscreens were NOT added (you asked for them to be removed in V61).
- Batting: new stance, weight transfer and follow-through per shot (Straight, Cover, On drive, Lofted, Pull, Cut, Flick, Sweep, Reverse Sweep, Defence, Punch), a Helicopter pose for a full, low Loft, a Leave pose (bat raised) for balls well outside the line, and slower recovery to the stance. Shot choice now follows line and length (no sweeps against pace, no cuts to full balls, short and wide goes behind square). Perfect contact adds sparks and dust and a 0.23 s slow-motion (SLOW-MO ON/OFF in Settings). Six zoom, shake, follow cam and ball trail already existed (V35/V59) and are unchanged. Timing windows and power are unchanged.
- Player card: collectible card (Bronze under 150, Silver 150-349, Gold 350-549, Elite 550+ rating), portrait with team-colour kit and helmet, rating, role, rank, five-stat radar and bars (Power, Timing, Placement, Consistency, Fielding), open flip, tap to spin, foil shine on Gold/Elite, SAVE CARD (share sheet or PNG download). Fielding is a style value from the name plus experience because fielding is not tracked yet. Small rating badge on every leaderboard row. The card still shows for each new batter and in the match.
- Leaderboard: 🗑 CLEAR DATA button inside the leaderboard with a CANCEL / CLEAR confirm. It wipes leaderboard + career stats (`cp_v62_players`), reseeds names at zero and refreshes at once. RESET PLAYER on a card resets one player. The Settings reset uses the same function. Sound, graphics, controls, `cp_v64` stadium picks and stadium records are not touched.
- Saves: new settings key `cp_v65`; `cp_v64` is read, never changed. Service worker `cp-v65`.

## Changelog V64 (STADIUM SYSTEM)
- NEW: 15 grounds, each with its own data entry (name, city, capacity, boundary size 58-72 m, pitch type, time of day, weather, crowd colours, description) and its own look. The 12 requested (Wankhede, Eden Gardens, Chepauk, Chinnaswamy, Narendra Modi, Arun Jaitley, Uppal, MCG, Lord's, Newlands, Dubai, Gaddafi) plus Ekana (Lucknow), Mullanpur (New Chandigarh) and Sawai Mansingh (Jaipur) so every IPL franchise has a home ground.
- Pitch types FLAT / GREEN / DUSTY / SLOW / BOUNCY change ball bounce, pace off the pitch, spin turn, wicket chance, boundary ease and the India T20I AUTO BAT simulation. Boundary size changes how often fours and sixes come and where deep fielders stand. The pitch texture changes colour, cracks, grass cover and dust; wear patches and footmarks build up over the innings.
- Pitch Report card before the toss (before the start in Chase, PvP and the IPL match intro): pitch, par score for your overs, who it helps, weather, time of day, bat/pace/spin bars.
- Graphics: every stadium is baked once to an offscreen canvas (own stand tiers and bowl shape, roof, floodlight layout, scoreboard design, sponsor boards, skyline, signature features, mowing pattern, outfield wear). Team-coloured crowd sections, flags, rain / haze / dew / cloud. GRAPHICS AUTO / LOW / MEDIUM / HIGH in Settings: LOW turns off crowd animation and weather effects.
- Stadium picker (preview card + bat/pace/spin bars) in Quick Match, Chase, Super Over, PvP and India T20I setup, plus a STADIUMS card on the main menu and in Settings. Remembers your last pick; RANDOM STADIUM option. IPL career uses the franchise home ground (away games use the host's ground, final at Narendra Modi).
- Time of day follows the stadium by default (new GROUND pill); DAY / EVENING / NIGHT / AUTO still override it.
- Stadium name on the scoreboard and result screen. Stadium Records screen: highest score, best bowling (yours) and most sixes per ground. Stored separately under the `cp_v64` key, your old saves are untouched.
- Fixed: PvP "EDIT PLAYING XI" button threw an error (`this.editXI is not a function`).
- Names: real ground names are used for personal play. For a public release switch GROUND NAMES to GENERIC (Settings or the picker) or edit the `gen:` fields in the V64 script. No logos or brand art are drawn; boards use invented words.
- Service worker is now `cp-v64`.

## Changelog V63 (INDIA T20I)
- NEW mode tile "🇮🇳 INDIA T20I" (first tile in the main menu): choose opponent (9 nations), overs (5/10/20), pitch, weather, toss (tap or automatic) and format (single or best-of-3 series).
- Pick your India XI from Indian players of all 10 IPL teams (130 players, role tags BAT/WK/ALL/BOWL, team filter, search). Checks: exactly 11, 1+ wicketkeeper, 5+ bowling options. Set batting order with arrows, choose captain, "Use last XI" is saved on the device.
- You bat India. The opponent innings offers ⚡ AUTO BAT (instant simulated score, based on overs, pitch, weather, opponent strength and your attack rating) or bowling it ball by ball yourself. If the opponent bats first, AUTO BAT sets your target and you chase.
- Result screen: both scorecards, margin, player of the match, series score. India batters feed the leaderboard (team shown as IND); opponent players never do.
- Opponent players are FICTIONAL names. IPL squads are approximate: edit the RAW list at the top of the V63 script to update them.
- Scoreboard shows IND / opponent code instead of YOU / AI in this mode.

## Changelog V62.2 (leaderboard fixes + new player card)
- FIXED: the floating LEADERBOARD button sat on top of the menu and the START / NEXT buttons, so taps on them opened the leaderboard instead. It is gone; LEADERBOARD is now a normal button inside the main menu and the end-of-match screen only.
- NEW player card: team-colour header, initials badge, world rank, this-innings score, runs / average / strike rate / high score / matches / balls / 4s / 6s / 50s / 100s and a rating bar. The auto card is a small non-blocking strip; tapping a batter opens the full card (Esc or tap outside closes it).
- Leaderboard: rank follows the tab you are on, fits phone screens without sideways scrolling, a batter who faced a ball is always ranked (a duck is no longer "unranked"), generic "TEAM BATTER n" placeholders are hidden, and no invented left/right-hand data (only known players show it).
- Long names (Bhuvneshwar Kumar, Nitish Kumar Reddy) are no longer cut at 16 letters; old saves keep their stats.
- PvP: "P1 / P2" replaced by player names (top-left score, FIRST BATTER buttons, scoreboard shows the batter at the crease, result card shows the real team codes instead of fixed SRH/RCB).
- sw.js was an empty file in V62; it is now a working service worker (`cp-v62c`).

## Changelog V62.1 (zero-start leaderboard)
- Every player now starts at zero (no invented stats); the old seeded numbers are wiped once on first load. The leaderboard fills only from real play. Players with no rating show as UNRANKED ("—") and the crown / WORLD'S NO.1 BATTER goes to the top real batter once someone has a rating.
- New LEADERBOARD button at the bottom of the menu and end-of-match screens (also in the pill card and menu list). Old V47 career totals are no longer imported.
- Service worker is now `cp-v62b`.

## Changelog V62 (player card + batters leaderboard)
- PLAYER CARD: shown for about 3 s when a new batter walks in (start of innings, after a wicket) in every mode, at the top edge so the pitch and controls stay clear. Tap the card to close it. It shows name (EDIT NAME, 16 chars, unsafe characters stripped), team, batting hand (RHB/LHB, cosmetic), matches, runs, balls, SR, HS, 4s, 6s, 50s, 100s, rating, and "WORLD RANK #N of M" with a crown for #1 and an up/down arrow for rank movement. It replaces the V46 per-batter name prompt (that auto-prompt is switched off in memory so there are never two prompts).
- Tap the striker's name in the scorecard pill's expanded view (shows "RANK #N" too) or a leaderboard row to open the card at any time; the match pauses while it is open (no pause menu is shown for this).
- RENAME: the new name is used on the pill, scorecards, commentary, replays and the leaderboard; stats follow the player through a rename map (`ids`) so a renamed player keeps their stats. Names already used by another player are refused.
- TRACKING: per player runs, balls, matches, innings, 4s, 6s, 50s, 100s (a 100 counts as a century, not also a 50, once per innings), highest score, dismissals. Saved in localStorage `cp_v62_players` (try/catch, corrupt data resets to the seed). Old V47 career totals are migrated once into a "YOU · CAREER" row; the old keys are not touched.
- LEADERBOARD: main menu > LEADERBOARD (also from the card). All batters, sticky header, search, tabs RATING / RUNS / SIXES / 100s, #1 gets a crown and WORLD'S NO.1 BATTER, own batters have a green edge, seeded players show SEED until they bat. Seeded from all squads (SRH, RCB, CSK and the other presets, PvP teams, default names, IPL teams, custom teams).
- RATING = round( min(avg,70)*5 + min(SR,190)*1.6 + sqrt(runs)*5 + 50s*3 + 100s*10 + 6s*0.8 ), where avg = runs / dismissals (runs / innings if never out). Players with no innings have rating 0. Ties break on runs.
- End-of-match summary shows the best own batter and "RANK a → b ▲d" against the ranks at the start of the match. Settings > RESET LEADERBOARD (tap twice to confirm).
- Service worker is now `cp-v62`.

## V62 test checklist
- Quick, chase, PvP, IPL and custom teams: a card appears at the start and after each wicket, then fades after about 3 s; tap to close; no V46 name prompt.
- EDIT NAME: rename, check the pill, scorecard, commentary, replay and leaderboard; play another match and confirm the stats continue. Try a name already used.
- Hit a 4, a 6, a 50 and a 100: card and leaderboard update at once and after a reload. A 100 adds one century and no extra 50.
- Leaderboard: #1 has the crown and WORLD'S NO.1 BATTER; sort tabs and search work; ranks match the card; scrolling is smooth at 360x640.
- Open the card from the pill while a ball is live: match pauses, closing resumes it. Pause button still works.
- Corrupt `cp_v62_players` in storage: game still starts and reseeds. RESET LEADERBOARD confirms and resets.

## Changelog V61 (clear stadium, pause, graphics)
- Removed both sight screens (far gray board and near white board) from every view, quality and replay.
- Cards off the stands: GOD MODE ribbon, OVERS chip, stamina box, WAGON button and stage ribbon are hidden. Stamina is a thin bar under the scorecard pill; OVERS, stamina % and a WAGON button are in the pill's tap-to-expand card. POWERPLAY and GOD MODE messages show as a small banner at the top for about 1.2 s.
- PAUSE: V60 had hidden the old pause bar (it checked the hidden scoreboard). New always-visible 44x44 Ⅱ / ▶ button top-right. Pausing freezes ball, fielders, timers, crowd and replays, suspends audio, and shows RESUME / RESTART / QUIT TO MENU on a dim overlay that blocks the joystick and HIT. The match also pauses when the tab is hidden. Esc or P toggles on desktop.
- Stadium graphics (baked): darker upper tiers with light/shadow bands, depth haze, cool day / warm dusk / bright night tint, tier fascia boards, roof edge, truss and support pillars, sponsor text on the LED boards, stand shadow on the outfield edge. LOW skips the extras.
- Service worker is now `cp-v62`.

## V61 test checklist
- BOWLER, WIDE and SIDE views and a replay: no gray or white sight screen anywhere; stands, pitch and controls are clear.
- At 360x640 only the pill, pause button, joystick, HIT and RUN/STAY are on screen. POWERPLAY / GOD MODE messages vanish after about 1.2 s.
- Tap the pill: overs, stamina, partnership and WAGON button work.
- Pause during a ball in flight, in a replay, in quick, chase, PvP, IPL and custom team: everything freezes, RESUME continues exactly, RESTART starts a new match, QUIT goes to the menu. Switch tabs: the match pauses.
- Day, Evening, Night and LOW / MED / HIGH / AUTO: roof, pillars, fascia, board text and shading look right; Reduced Motion still fine.

## Changelog V60 (stadium first)
- Old big scoreboards (HUD, league HUD, PvP board, top bars, commentary strip, ball-info strip, shot badge) are hidden. One small scorecard pill (top-left): team score, overs + CRR or target/RRR, last-6-balls dots, PvP shows both scores, IPL shows logo + accent stripe. Tap for batters / bowler / partnership for 3 s. Fades to 40% during ball flight.
- Settings > SCORE DISPLAY: SMALL (default) / MINIMAL / OFF. FOUR / SIX / WICKET banners moved to the top and last about 1.2 s.
- Settings > STADIUM VIEW: BROADCAST / WIDE STADIUM (default) / HIGH ANGLE (higher camera, wider lens; bake, live and replay use it).
- Stadium (baked once per view/quality/time of day): curved LED boards with sponsor colours, boundary cushions, sight screens at both ends, tier railings, aisle lines and roof-overhang shadow, media box and scoreboard tower. Live: sunset glow, haze, floodlight bloom (night, HIGH), birds (day), waving flags and flash-lights on big moments (MED/HIGH). Reduced Motion turns off birds, flags and flashes. LOW skips boards, stand details and extras.
- Service worker is now `cp-v62`.

## V60 test checklist
- Start quick, chase, PvP, IPL and a custom-team match: only the small pill, joystick, HIT, RUN/STAY and pause are on screen; scores, overs, CRR/RRR, target and dots are correct.
- Tap the pill: details show for 3 s. During ball flight it fades. FOUR/SIX/WICKET banner disappears after about 1.2 s.
- SCORE DISPLAY SMALL / MINIMAL / OFF change the pill at once.
- STADIUM VIEW BROADCAST / WIDE STADIUM / HIGH ANGLE: more stands visible; follow camera, ball tracking and replay still line up.
- Day, Evening, Night: sunset glow, floodlight bloom, boards, sight screens, media box and tower look right. Check LOW / MED / HIGH / AUTO and Reduced Motion. Try 360x640 and landscape.

## Changelog V59 (ball tracking, ground graphics)
- Ball tracking (Settings > BALL TRACKING: ON / TRAIL ONLY / OFF, default ON): after a shot the WIDE camera follows the ball with an eased zoom + pan, glowing comet trail along the real flight path (white ground, gold lofted, red four/six), crisp contact shadow that tightens near the ground, pulsing landing/crossing ring, ring under the chasing fielder, distance + speed label at the end of the flight, a small ball-flight chip (distance, speed, landing zone) at top right, and a landing X that stays until the next ball.
- Boundaries: short slow-motion beat before the rope, flash on the rope and a small camera kick. Speed and six carry are estimates for display.
- Replay: the same trail, ring and follow camera are used, plus a small top-down wagon-wheel line for the shot.
- Ground (baked into the stadium, once per view/quality/time of day): lit centre falling off toward the boundary, cricket-square tone with tight stripes, soft light/dark patches, blade texture (MED/HIGH), floodlight pools at night, sponsor-colour band behind the rope, rope shadow and thicker rope, orange/white circle cones.
- Reduced Motion: no follow camera, no slow-mo, no flash or kick. LOW quality skips patches and blade texture.
- Service worker is now `cp-v62`.

## V59 test checklist
- Settings shows BALL TRACKING; switch ON / TRAIL ONLY / OFF and confirm the camera, rings and label follow the choice.
- Hit a ground shot, a lofted shot, a four and a six: trail colour changes, ring appears for air shots and boundaries, label shows after the ball stops, chip appears top right, landing X remains until the next ball.
- Six/four: brief slow beat, flash on the rope, then camera eases back. Hit a catch: ring under the fielder.
- Watch the replay of a shot: follow camera, trail and top-down line show.
- Day, Evening and Night: ground glows toward the middle, night shows floodlight pools. Check LOW / MED / HIGH and AUTO.
- Turn on Reduced Motion in the device settings: no zoom follow, no slow-mo, no flash.
- Joystick + HIT batting, PvP overs, modes, custom teams still work; no console errors; offline works; Update ready toast appears after deploy.

## Changelog V58.1 (shot buttons removed, overs selector, update reliability)
- REMOVED the on-screen shot panel (DRIVE, PULL, CUT, SWEEP, SCOOP, LOFT, FLICK, BLOCK). Batting is now joystick + HIT; the game picks the shot from the delivery and your joystick direction.
- OVERS selector: the five OVERS and WICKETS pills now sit on one row on narrow phones (before, 20 wrapped onto its own wide row). The START button shows the choice, e.g. `START - 20 OVERS - 5 WICKETS`.
- Verified in a headless browser: PvP with 20 overs gives `S.overs=20`, `lim=120`; the first innings ends at 120 balls and the second innings also runs 20 overs.
- Service worker `cp-v58b` now revalidates every request (`cache:no-cache`) and takes over immediately, so an old cached build cannot keep serving. If you still see 2 overs, hard refresh once (or clear site data) and check the version label at the bottom shows V58.1.

## Changelog V58 (PvP overs fix, player graphics, fielder dives)
- FIXED: Player vs Player OVERS. The match object was created before the OVERS pill was chosen, so picking 20 still played the default 2 overs. The START button now writes the chosen overs into the match, and a guard in the V58 layer re-applies `pvpOvers` before every innings. 1, 2, 5, 10 and 20 overs all work; the over counter, scoreboard and innings end follow it.
- New `<script id="v58">` layer plus small hooks in the V55 figure (`V35.v58.folds`, `.hem`, `.crease`).
- PLAYER GRAPHICS (PLAYER STYLE = DETAILED, MED/HIGH quality, close figures): shirt fold creases and a lit shirt edge that follow the light direction, soft belly shade, hem flare with a trim line and a cast shadow on the trousers, trouser crease on each thigh and knee wrinkles.
- FIELDING ANIMATION: the fielder now dives for catches (diving catch with dust) and for ground balls he has to stop, using an improved dive pose (trailing legs, reaching hands, head up). He still runs first, then dives, then throws.
- DEPLOY: `.github/workflows/pages.yml` is included, so every push to `main` redeploys. Set Settings > Pages > Source: GitHub Actions once. `deploy.sh` still works for the branch method.
- Version V58, cache `cp-v58`.

## Test checklist V58
- PvP: pick 20 overs, START: the HUD shows `0 / 20`, the innings runs to 20 overs or all wickets. Repeat with 1, 5, 10: each match length matches the pill; the second innings uses the same overs.
- Quick, Chase, Super Over, IPL and Practice still use their own overs.
- Settings > PLAYER STYLE = DETAILED, quality MED/HIGH: close batter, bowler and keeper show shirt creases, hem flare and trouser creases in DAY, EVENING and NIGHT. CLASSIC shows the old figures. LOW quality skips the extra detail.
- Hit catches to a fielder: some are diving catches; the fielder lands with a small dust puff. Hit ground balls to a distant fielder: some dives to stop the ball, then the throw.
- Reduced Motion on: no new motion besides the dive pose. FPS stays near 60 on LOW and MED.
- Offline works after one online load; the "Update ready" toast appears after deploying `cp-v58`; console has no errors.

## Changelog V57 (pitch wear, stadiums, audio)
- New `<script id="v57">` layer. Small hooks were added in the v35 layer: `V35.PT` (pitch texture), `V35.pitchHook` (called after the pitch is baked) and `V35.venueDef` (read by the stadium bake). The bake cache key now includes the venue.
- PITCH WEAR: the pitch strip is repainted ball by ball from the match's wear value (the same value that drives turn and bounce in Real mode; Practice and other modes use balls bowled). Each tenth of wear adds dried rough patches at the footmarks and good length, more and wider cracks (kind matters: DUSTY/DRY crack most, GREEN/FLAT least), cracks get darker with a lit edge, and loose dust along the corridor. A new match always starts with a fresh pitch. Toasts at 40% ("PITCH WEARING") and 70% ("PITCH BREAKING UP"). Lighting changes re-apply the wear.
- STADIUM VARIANTS: ARENA (original), COASTAL (blue/white seats, pale roof), FORTRESS (maroon and gold stands, warm roof, taller bowl), HILLSIDE (low green banks, open sky). Settings > STADIUM = AUTO or a fixed ground. AUTO uses the IPL home venue (Mumbai and Chennai coastal; Delhi, Jaipur, Lucknow fortress; New Chandigarh hillside; Bengaluru, Hyderabad, Ahmedabad, Kolkata arena) and a random ground in other modes. Chosen once per match.
- AUDIO: three buses with sliders in Settings > AUDIO MIX (MASTER, CROWD, EFFECTS, saved on the device; the old VOLUME slider still applies on top). Reactive crowd: murmur, roar and stadium rumble layers; the level follows match tension (late overs, chase rate, wickets), hushes while the bowler runs in, and swells with rolling applause for fours and sixes and a bigger roar for a wicket. Bat sounds: sweet middle (crack), normal, mistimed or toe (dull), defence (soft), thin edge (tick plus nick). Bounce sound changes as the pitch wears. Bowled and LBW wickets add a stumps clatter.
- Version V57, cache `cp-v57`.

## Test checklist V57
- Settings > STADIUM: choose each ground; start a match: the stands, seats, boards, roof and grass tint change; AUTO in IPL uses the home venue; the choice survives reload.
- Start a new match after a long one: the pitch is fresh. Play several overs: cracks and rough patches grow, the two toasts appear; works in DAY, EVENING, NIGHT.
- Settings > AUDIO MIX: MASTER, CROWD and EFFECTS sliders change loudness live and survive reload. At 0 CROWD the crowd is silent but bat sounds remain.
- Play: bat sounds differ between a defence, a normal shot, a perfectly timed shot and an edge. A four gives applause, a six a bigger roar, a wicket a roar and (for bowled) a stumps clatter. The crowd gets louder in a tight chase and quiet while the bowler runs in.
- Pause or return to the menu: crowd drops to a low murmur. No audio errors in the console on first tap (audio starts on the first touch, as before).
- All earlier V55/V56 checks: modes start and finish, run/stay, fielding table, custom teams, PLAYER STYLE, faces, name prompt portrait, POTM.
- Offline works; the "Update ready" toast appears after deploying `cp-v57`; console has no errors.

## Deploy to GitHub Pages (V56 quick path)
1. Create an empty repository on GitHub (for example `world-of-cricket`), public.
2. Unzip this project. In the project folder run: `bash deploy.sh https://github.com/YOUR-USER/world-of-cricket.git` (it runs git init, commit and push to `main`). Or upload every file in this folder with GitHub's "Add file > Upload files" (keep the `icons` folder).
3. GitHub > repository Settings > Pages > "Deploy from a branch" > branch `main`, folder `/ (root)` > Save.
4. After about a minute the game is live at `https://YOUR-USER.github.io/world-of-cricket/`. Open it once online so the service worker caches everything (works offline afterwards).
5. Re-deploy: unzip the new version over the folder, run `deploy.sh` again. Players with the old version see the "Update ready" toast because the cache name changed (`cp-v57`).
Nothing needs a build step; `.nojekyll` is included.

## Changelog V56 (player faces + head gear)
- New `<script id="v56">` layer. The head is now drawn by a face renderer hooked into the V55 figure (`V35.v55.head`), so every player in every mode gets it. PLAYER STYLE = CLASSIC still shows the old look.
- Designed face: 3 face shapes (oval, round, square jaw), ears, brows with thickness, eyes (white, iris colour, pupil, highlight, lids), nose with light/shadow, mouth, cheek light, jaw shadow, forehead highlight. Features turn with the head (3/4 view squeezes the far eye, moves nose and mouth).
- Expressions that follow the game: focus (batter during the ball or swing, keeper, bowler in delivery), grin (batter after a four or six), shout (fielders and keeper after a wicket), sad (batter after a wicket, bowler after a boundary). Natural blinking at close range (off when Reduced Motion is on).
- Looks are seeded from the player's NAME, so every player keeps a stable face: skin tone (matches arms and legs), hair style (crop, side part, curly, buzz, tied, shaved), hair colour, stubble, full beard, moustache, goatee, eye colour, brow weight, optional zinc stripe on the nose by day. Change a player's name in the name prompt and the face changes with it.
- Head gear redesigned: batter and keeper helmet now shows the face behind a steel grille with peak, ear guards, chin strap, shell stripe and shine; cap has brim shadow on the face, seam and button; umpire hat has a wide brim with shadow. Back view shows hair, helmet shell or cap back.
- Level of detail: LOW = two eye dots and a mouth line for key players only; MED = full face for batter, bowler, keeper; HIGH = full face plus blink, highlights, nostrils and cheek colour. Far fielders keep the simple head.
- Face portraits: the "Change player name?" prompt shows a live portrait of the typed name; the Player of the Match card shows the winner's portrait with a grin.
- Version V56, cache `cp-v56`.

## Test checklist V56
- Settings > PLAYER STYLE: DETAILED shows faces; CLASSIC shows the old figures; the choice survives reload.
- Start Practice, Quick and PvP: batter (back view then front view when turning), bowler, keeper and nearby fielders show hair/cap/helmet; eyes, brows, nose and mouth are visible on the close figures at 360x640 portrait and landscape, in DAY, EVENING and NIGHT.
- Batter helmet: face is visible behind the grille, peak does not cover the eyes. Keeper wears a helmet too.
- Hit a four or six: batter grins for about 2.5 seconds. Take a wicket: fielders shout, the batter looks sad.
- Different player names give different faces; the same name always gives the same face; arms and legs match the face skin tone.
- New batter prompt: the portrait appears above "CHANGE PLAYER NAME?" and changes while typing; it does not stretch to full screen.
- Finish a match, open Dashboard > POTM: portrait shows at the top of the card.
- Quality LOW / MED / HIGH: no frame drops versus V55; Reduced Motion on: no blinking.
- Offline after one online load works; the "Update ready" toast appears after deploying `cp-v57`.
- Console has no errors during all of the above.

## Changelog V55 (players + calling + fielding)
PART A - PLAYER GRAPHICS (new `<script id="v55">` layer; wraps `drawFigure` through `V35.figHook`, so batter, non-striker, bowler, keeper, fielders and umpires all get it)
- Tapered limbs (thicker thigh/upper arm, thin wrist/ankle), shaped torso with shoulders, neck, non-round head with ears and jaw. Builds differ by role (keeper stockier, fast bowler longer legs).
- Kit: collar V, sleeve trim, side stripes, team strip (code) on chest, back number and team code, pads with straps and knee roll, batter thigh pad, gloves with cuffs (keeper gloves bigger), shoes with dark soles, helmet with grille and peak for batter AND keeper. Colours follow the team kit (PvP, IPL, custom teams), trim colour defaults to a contrasting shade.
- Lighting: limbs get a lit edge and a shadow edge from the light direction; everything darkens at night, warms in the evening, cools under floodlights (uses `palette(lightLevel())`). New soft contact shadow plus tapered cast shadow.
- Faces: 5 skin tones, 6 hair styles, beard variant, caps, umpire hat; brows and eyes only at close range (HIGH quality, large figures).
- Animation: bat swing now starts from a visible backswing and follows through per shot (drive, loft, pull, cut/punch, flick/glance, sweep, reverse sweep, defence), eased with smooth curves. Bowling: load, front-arm reach, release and follow-through. Keeper crouch and a sideways dive for wide balls. All poses are eased (no snapping).
- Speed: level of detail. Far fielders use a few-segment simple figure; mid fielders no text/face; full detail only for batter, bowler, keeper (MED/HIGH). LOW quality uses the simple fallback everywhere except a medium figure for the three key players. Tiny figures still use the classic V35 LOD.
- Settings > PLAYER STYLE: CLASSIC (old look) / DETAILED.
PART B - GAMEPLAY
- RUN / STAY calling (batting): after a shot that leaves a possible extra run, two big buttons appear: STAY (bank the runs) and RUN +1 (shows SAFE / RISKY / SUICIDE and the out %). Space = run, S / Down = stay. The risk is computed from the ball's time, the fielder's distance to the throw end, his arm rating and a dive bonus. No answer in 2.3 s = STAY. Success adds a run; failure is RUN OUT (not credited to the bowler).
- FIELDING: every fielder has a name from the fielding XI. Catches can now be DROPPED (EASY 14%, NORMAL 9%, HARD 6%, PRO 4%, GOD 2.5%; keeper/slips hold more; harder for very hard hits). The ball log (`CP.V53.log`) now records `cb` (catcher), `fl` (fielder), `ro` (run-out fielder) and `dr` (dropped).
- Dashboard > BOWLING shows a FIELDING table (catches, run-outs, drops); POTM shows the best fielder line when someone took a catch or run-out. Toasts show the catcher / run-out fielder.
- PvP > CUSTOM TEAMS: team name, 3-letter code, two colours (kit + trim) and all 11 player names per side; saved on the device, reset button included. Picking a preset team afterwards clears the custom look for that side.
- Version V55, cache cp-v55.

## Test checklist V55
- Settings: PLAYER STYLE toggles CLASSIC / DETAILED; both draw correctly; reload keeps the choice.
- Players at 360x640 portrait and landscape, DAY / EVENING / NIGHT: batter, bowler, keeper, fielders and umpires drawn with kit detail; evening looks warm, night darker; no sideways scroll.
- Quality AUTO / LOW / MED / HIGH: FPS counter (Settings > FPS COUNTER) stays near 60 on LOW and MED. Reduced Motion still stops screen shake.
- Play a ball with each shot (Drive, Pull, Cut, Sweep, Loft, Flick, Block): the bat goes back, through and over, no snapping.
- Bowl a Chase match: run-up, load, release; keeper dives for a wide ball.
- Quick / Chase / Super Over / PvP / IPL / Practice / God Mode / Daily: all start and finish; scorecard total equals the match screen.
- Hit a ball that gives 1 run with a far fielder: STAY and RUN +1 appear with a risk read-out; STAY banks the run; RUN +1 either adds a run or gives RUN OUT. Space and S work on keyboard.
- Hit many catchable balls on EASY: some are DROPPED (toast), the batter is not out. Take a catch: toast shows the catcher; dashboard > BOWLING shows the FIELDING table; POTM shows the best fielder.
- PvP > CUSTOM TEAMS: edit name, code, both colours and a player name, SAVE: the PvP screen, kits, scoreboard and scorecard use them. RESET restores the preset. Picking SRH / RCB / CSK afterwards restores that preset look.
- Offline (airplane mode) after one online load: the game starts. After deploying a new cp-v55 build the "Update ready" toast appears and Reload works.
- Console: no errors during all of the above.

## Changelog V54 (controls)
- Bigger touch targets: shot buttons (DRIVE, PULL...), RUN, BOWL, top buttons and the joystick, with arrows on the joystick.
- Instant response: RUN, BOWL and shot buttons fire on touch instead of waiting for the click.
- Haptic tap on every control (skipped with Reduced Motion).
- New 🎮 button (top right during a match) cycles right-hand / left-hand and normal / large layouts, saved on the device.
- Version V54, cache cp-v54.

## Test checklist V54
- Phone portrait and landscape: no control overlaps the HIT button, joystick or score.
- Tap RUN, BOWL and a shot button once: it triggers exactly once (no double fire).
- 🎮 cycles four layouts; reload keeps the choice; left-hand mirrors the whole layout.

## Changelog V53
- BOWLER ATTRIBUTION: every ball now records bowler, wickets and catches (PvP uses team bowler names, other modes show You / AI Bowler).
- BOWLING FIGURES (dashboard > BOWLING): overs, runs, wickets, economy per innings.
- POTM now compares best batter and best bowler.
- Version V53, cache cp-v53.
- Already in the game from earlier versions: IPL league with 10 teams (incl. MI, KKR, DC, RR) and QF/SF/Final.
- Not in V53: Run/Stay calling, fielding AI, custom team editor (see NEXT_PROMPT.md).

## Test checklist V53
- Play a PvP or IPL match; dashboard BOWLING lists bowlers with O, R, W, ECO that match the scorecard totals.
- A match where a bowler takes 2+ cheap wickets: POTM shows the bowler.
- Run-outs are not credited to the bowler.

## Changelog V52
- PLAYER OF THE MATCH (dashboard > POTM): best batter from the real ball log (runs, 4s, 6s, strike rate), card plus SHARE IMAGE, and a toast when a match ends.
- DAILY CHALLENGE (dashboard > DAILY): one seeded chase per day (overs, difficulty, time of day), same for everyone. Win to extend your streak; recent results kept locally.
- Version V52, cache cp-v52.
- Not in V52: Run/Stay, fielding AI, tournament, new teams, art and audio passes (see NEXT_PROMPT.md).

## Test checklist V52
- Dashboard shows DAILY and POTM buttons under SCORECARD.
- DAILY > START begins a chase with the shown settings; win it and the streak becomes 1.
- Finish any match: POTM toast appears and the POTM card matches the scorecard top scorer.

## Changelog V51 (repair release)
- FIXED: sw.js was empty, so offline play and the install prompt did not work. It now caches the game, cleans old caches, and supports the Update ready button.
- Removed stray files (icons/L, duplicate root icons). Added .nojekyll.
- Bump `V` in sw.js each release (now cp-v51).

## Test checklist V51
- Open the live site once, go offline, reload: the game still loads.
- Deploy a new version: the Update ready toast appears and Reload applies it.

## Changelog V50
- SCORECARD (dashboard > SCORECARD): built from a log of every real ball in Quick, Chase, Super Over and IPL. Per innings: batting card (runs, balls, 4s, 6s, strike rate, dismissal), extras, dots, fall of wickets with partnership runs, and runs per over. SHARE IMAGE makes a PNG (share sheet on phones, download otherwise).
- ACHIEVEMENTS (dashboard > ACHIEVEMENTS): First Six, Half-Century, Century, Over of Sixes, First Wicket, Hat-trick, Ten Wins, First Match. Unlock toasts, gallery with locked/unlocked state.
- RECENT FORM on the dashboard: last 5 finished matches (W/L for chases, dash for other modes).
- Version V50, cache cp-v50.
- Not in V50: Run/Stay call, fielding AI, new teams, tournament, daily challenge, Player of the Match, art and audio upgrades.

## Test checklist V50
- Play a Chase to the end, open SCORECARD: totals match the match screen.
- Hit a six while batting: First Six unlocks. Check the gallery.
- SHARE IMAGE downloads or opens the share sheet.

## Changelog V49 (graphics finishing pass)
- LIGHTING GRADE by time of day: warm sun glow (Day), orange sky tint (Evening), cool tint plus floodlight glow (Night). Updates when the time of day changes.
- Vignette, horizon haze, and in BROADCAST style a top/bottom shade.
- Crowd camera flashes in the stands (Broadcast style, Medium/High quality, Evening/Night, off under Reduced Motion).
- AUTO QUALITY: if Graphics is AUTO and the average FPS stays under 45 for 5 seconds, quality drops one level with a toast.
- Settings > GRAPHICS STYLE: Classic / Broadcast and a FINISHING PASS on/off switch.
- Not changed: player bodies, bat and stump models, pitch cracks (still the V48 art).
- Version V49, cache cp-v49.

## Test checklist V49
- Start Practice in Day, Evening and Night: the look changes and the HUD stays readable.
- Settings: switch Classic/Broadcast and turn FINISHING PASS off/on.
- Play a few balls on a low-end phone: no stutter; with Graphics AUTO, a quality-lowered toast may appear.

## Changelog V48
- NEW DASHBOARD: hero with a big PLAY / CONTINUE IPL button (tinted by your IPL team), profile strip (matches, wins, career runs, wickets), level + XP bar, game-mode cards (Quick, Chase, Super Over, PvP, IPL, Practice, God, How to play), last-match card with REMATCH, and a bottom nav (Home, Play, Stats, Teams, Settings).
- QUICK PLAY SHEET: tapping Quick, Chase or Super Over opens one bottom sheet for overs, difficulty and time of day, then START.
- XP is computed from real data: career runs + 20 per wicket + 50 per win.
- BOWLING: a variation ball now needs 2 balls to recharge when you bowl (shows VARIATION RECHARGING).
- Version V48, cache cp-v48.

## Test checklist V48
- Home: every card opens its mode; PLAY MATCH opens the sheet; START begins the match.
- Bottom nav: Stats, Teams, Settings open and come back to the dashboard.
- Finish a chase: the last-match card shows WON/LOST and REMATCH works.
- Bowl in Chase: pick VARIATION twice in a row; the second shows VARIATION RECHARGING.
- Check at 360x640 portrait and landscape: no overlap, no sideways scroll.

## Changelog V47
- BOWLER STAMINA: bowlers tire as a spell goes on (and across a long over). Tired bowlers lose accuracy and pace and bowl loose balls (marked LOOSE). Live stamina bar shown while you bowl or in PvP.
- DEW: at night in the second innings, bowlers lose grip (less accuracy, less turn) and balls are marked DEW.
- PREDICTABILITY PENALTY: playing the same shot 3+ times in a row cuts its power (PREDICTABLE banner). Mix your shots.
- CAREER STATS (Settings > CAREER STATS): runs, balls, SR, 4s, 6s, dots, wickets, economy, from real ball results (solo modes; not PvP/Practice). Reset button included.
- Settings: FPS COUNTER, REDUCED MOTION (stops screen shake).
- Version label V47, service-worker cache cp-v47.

## Test checklist V47
- Settings: toggles work; CAREER STATS opens and BACK returns.
- Bowl a Chase match: stamina bar falls over the over; LOOSE balls appear when low.
- Hit the same shot 4 times: PREDICTABLE banner shows and the ball travels less far.
- Quick, Chase, Super Over, PvP, IPL, Practice, God Mode still start and finish.

## Changelog V46
- NEW TEAM: Chennai Super Kings (CSK, yellow kit) joins SRH and RCB. On the Player vs Player screen pick each player's team (SRH / RCB / CSK); picking a team the other player has swaps them. Kits, scoreboards, labels and AI bowlers follow the choice and it is remembered.
- NAME PROMPT: every batter who walks in (both openers and each new batter after a wicket) gets a "Change player name?" card. Save, Keep, Enter or Esc. The match freezes while it is open and the name is stored in Teams & Players. Untick "Ask for every new batter" (or use Settings > Name prompt) to turn it off.
- Milestones: 25 (short games), 50 and 100 banners, 30/50/100 partnership banners, crowd cheer and LED flash.
- Haptics on four, six and wicket (Settings > Haptics).
- Team-colour accent bar across the top for the batting side.

## Changelog V45
- PAUSE (Ⅱ / ▶) and EXIT (✕) buttons, top-right under the score bar, visible during every match. Exit asks for confirmation. Esc or P also pauses.
- PvP fix: the bowler shown (top bar and stadium scoreboard) now always comes from the fielding team, so RCB batting shows SRH bowlers and SRH batting shows RCB bowlers.

## Changelog V44
- Stadium scoreboard: a white board in the stands showing the batting team, score/wickets, overs, both batters (runs, balls, SR), the bowler's figures, this over's balls, and CRR or NEED-OFF in a chase.
- `CP.V44.show(false)` hides it, `CP.V44.show(true)` shows it again.

## Changelog V43
- Crowd camera flashes in the stands (more at night and after boundaries).
- Kits get a side stripe down both flanks.
- Projected score chip when batting first (from the 2nd over).
- Chase tension: "NEED x OFF y" banner each ball in the last two overs.
- `CP.V43.flash()` triggers the flashes for testing.

## Changelog V42
- Boundary impact: sixes and fours kick the screen, flash the LED ribbon, pulse a gold glow and fire the crowd.
- Wickets give a short screen kick and LED flash.
- Over summary after every over (runs, dots, wickets) and a team milestone banner every 50 runs.
- `CP.V42.kick(true)` fires the six effect for testing.

## Changelog V41
- Players: waistband, rim light, collar, chest logo, back numbers, red grip tape, bat toe shading and sticker.
- Stadium: roof canopy with lit lip, animated LED ribbon along the rope, horizon haze, anamorphic floodlight streaks at night.
- Batting view: lower, closer, tighter camera with a gentle push-in while the bowler delivers.
- Gameplay: RHYTHM combo (3 well-timed attacking shots in a row = small contact bonus), PRESSURE meter (3 dots in a row, then a well-timed shot is rewarded). Resets on a wicket or mistimed shot.
- `CP.V41.set(rhythm,dots)` exists for testing.

## Changelog V40
- Graphics: softer sight-screens (no more glaring white block), soft glow halo around the ball so it reads against crowd and sky.
- HUD: momentum meter moved to the top-right (no longer hidden under the joystick); pitch/field info strip fades after 2 balls.
- Gameplay: timing feedback on every shot (PERFECT / GOOD / OKAY / MISTIMED) with boundary distance.
- Gameplay: FOCUS meter. Three perfect-timed attacking shots arm a POWER SHOT: your next attacking shot is guaranteed to fly. Resets on a mistimed shot or a wicket.
- `CP.V40.setFocus(pips, armed)` exists for testing.

## Test checklist
- Quick match: hit with good timing, see the label + FOCUS pips fill; after 3, "POWER SHOT READY"; next attacking shot is a six.
- Mistime a shot: pips reset. Lose a wicket: pips reset.
- Chase, Super Over, Practice, PvP, IPL career, God Mode still start.
