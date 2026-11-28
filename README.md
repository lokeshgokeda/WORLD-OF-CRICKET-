# WORLD OF CRICKET V73.1

V73.1 = V73 + one new patch layer `<script id="v731">` (after v73). Older layers are not rewritten; every feature is wrapped in `safe()`.
Settings live in the new key `cp_v731`; `cp_v72` and `cp_v73` are untouched. Service worker cache is `cp-v731`. Title, boot text, menu label and `CP.VER` read V73.1.

## What changed
**Gameplay**
- **Timing**: the timing error is divided by a per-difficulty window before the engine grades the swing. Shown windows: PERFECT +-44 / 35 / 28 ms and GOOD +-75 / 60 / 48 ms on Easy / Medium / Hard (PRO and GOD tighter). A small grade pill (PERFECT / GOOD / EARLY / LATE) appears beside the batter, never on the ball. PERFECT clean shots get +6% speed.
- **Mishits, not random outs**: an inside edge only beats the stumps when the timing was EARLY or LATE; with good timing it becomes a mishit that can be caught. Medium adds a small chance (3%, Hard 6%) that a clean-but-not-perfect shot is mishit; Easy softens 30% of edges.
- **Bowling variety**: pace, swing (out/in), seam, off spin, leg spin, yorker, bouncer, slower ball, wide yorker. Chosen from pitch type, phase (PP / middle / death), chase pressure, the last balls to that batter and the bowler's kind. Never more than 3 identical balls in a row. A small tag shows the delivery type at release.
- **Catches**: a caught result is re-rolled from fielder distance, ball speed, fielder skill and home advantage (about 35-99%); a failed roll becomes a dropped chance with runs. The resolved result is never changed by animation.
- **Running**: a CALL pill (YES / WAIT / NO from the run risk), run count, throw end (bowler's or keeper's) and a clean RUN OUT banner with the fielder. Run-out odds still come from V55 (fielder distance and arm).
- **Difficulty** adds timing window, bowler accuracy (line/length error 36% / 20% / 10%) and edge chance (see above); the numbers are printed in the pause menu. Older layers still scale some other things by difficulty (see NEXT_PROMPT).
- **Phase feel**: powerplay keeps at most 2 fielders deep, death overs keep at least 4 (checked at each over start, with a short chip); last-over vignette (stronger when the chase is close).
- **Next ball**: 0.6 s after a normal ball, 1.0 s after a wicket (the engine held the AI bowler an extra 1.0 s; only that hold is shortened). No replay of any kind.

**Graphics / HUD**
- Pooled particles (140 max, capped by quality), dust puffs on bounce, bounce mark colour/size by pitch type (dust on Turner/Dry, dark on Green), boundary spark + rope jolt, floodlight glow at night, ball trail length capped by quality.
- Graphics auto-drop one level (HIGH -> MEDIUM -> LOW) if fps stays under 24 for about 6 s (AUTO mode already does this in V49).
- HUD: score strip is 2 lines (stadium line hidden), 44px tap targets, two tutorial hints over the pitch hidden, and the three round floating buttons of older layers are hidden while a match is live.

## Not in V73.1 (see NEXT_PROMPT.md)
Medium T20 par is NOT yet 150-170 (measured about 230-270 with a typical-player model; the untouched V73 scores the same). Batter/bowler animation smoothing, new sky/pitch textures and a drawn throw animation were not built. An optional mistime rule (`cfg.carry`, off by default) exists for tuning.

## Tests (Playwright, headless Chromium, real game code): `tests/`
Run with Python + Playwright. `t_v731.py` (replay absent, R key inert, fps, console errors; quick / super over / chase at 390x780 and 1280x720), `t_v731_grade.py`, `t_v731_logic2.py` (variety over 500 balls, catch rate), `t_v731_run.py` (run-out, call pill, banner), `t_gap.py` (next-ball gap), `t_layout731.py` (360x640, 390x780, 780x360, 1024x768, 1440x900), `t_pwa.py` (needs `python3 -m http.server 8765` in the folder). `lib_fast.py` is a virtual-clock harness that steps the real game code faster than real time.

---

# WORLD OF CRICKET V73

V73 = V72 + replay removed + faster next ball.

- All replays are gone: instant replay, wicket replay (V66), auto replay (V71), the REPLAY button, the R key, the replay bar and its settings. `CP.Rep` is now an inert stub that can never turn on, and the V73 guard (`<script id="v73">`) keeps it off.
- Sixes keep an instant banner + burst and no longer pause the match.
- Wait before the next ball is now 0.6 s (1.0 s after a wicket); it was 1.3-2.2 s plus the replay.
- New localStorage key `cp_v73`; every V72 key (including `cp_v72`) is untouched, so old saves still load.
- Service worker cache bumped to `cp-v73`.
- Test: `python3 tests/t_v73.py quick` (replay never opens, no replay DOM, no JS errors). Needs Playwright.

Not in V73 (planned for V73.1, see NEXT_PROMPT.md): graphics upgrade and the gameplay upgrade.

---

# WORLD OF CRICKET — ASCENSION V72
**Ground, Pitch & Home Advantage update.** Single-file HTML game (`index.html`), offline PWA, no external libraries.

## New in V72
- **Venue screen in every mode** (Quick, PvP, Practice, Super Over, Chase, T20, ODI, Test, Tournament, Series). Pick a ground and a pitch; a live pitch report card updates as you choose. IPL lets you pick the pitch on the match-intro screen (the ground is the fixture's home ground).
- **Grounds**: the 15 existing stadiums, each with its own look, boundary size and natural pitch.
- **Pitches**: Flat Road, Dry/Spin, Green/Seam, Bouncy, Slow/Low, Dusty Turner, Used/Worn, or AUTO (the ground's natural pitch). Each changes real ball physics (bounce, pace, turn, seam), the catch/boundary factors and the par score. Weather, dew, day/night and the pitch-condition systems are the existing ones.
- **Pitch wear (optional)**: a Test pitch breaks up across the innings; a T20/ODI pitch slows slightly. Used/Worn starts already worn.
- **Home advantage** (OFF / LOW / NORMAL / HIGH, default NORMAL): batting timing and boundary chance, fewer mishits, bowling accuracy and wicket chance, home-pitch use, catching and ground fielding, home-colour crowd with louder/quieter reactions, a HOME ADVANTAGE badge on the HUD, in the match-info strip and in the pitch report. Every value is small and hard-capped (NORMAL is about +6% scoring, +10% bowling accuracy, +4% catching). It only shifts normal outcome odds; it never decides a result.
- **Home side**: IPL, Tournament and Series fixtures default to the home team's own ground (SRH: Rajiv Gandhi, Uppal). In PvP you choose the home side (or neutral); in Quick Match you choose YOU / OPPONENT / neutral. Finals, tournament knockouts and neutral-venue series show **NEUTRAL VENUE** and give no advantage.
- **AI-vs-AI simulations** use the same modifiers (SIM, Tournament, Series). V72 also adds a coin toss to simulated fixtures (V71 always let the first-named team bat first, which handicapped it) and a 7th sim bowler so a bowler can no longer be pushed past the 4-over / 10-over quota.
- **Team-vs-venue records** (matches, W/L/T, average score) saved in `cp_v72`, shown in the pitch report and used to nudge the par score by at most ±6%.
- Settings live under Match Modes -> VENUE & HOME ADVANTAGE (home advantage level, pitch wear, series venues). Series setup has a HOME & AWAY / NEUTRAL toggle.

## Storage keys
All V71 and earlier keys are unchanged (`cp_v62_players`, `cp_v64` ... `cp_v71`). New settings and records use `cp_v72`.

## Tests that were run (headless Chromium, real game code)
Selection in all modes; pitch physics through real ball launches (Turner > Dry > Road for turn; Green most seam; Bouncy highest bounce; Slow lowest); SRH at Uppal home bonus and SRH away none; neutral venues none; caps; ~5,000 simulated T20 fixtures at NORMAL = about 60% home wins (OFF = about 50%); tournament SIM LEAGUE home win rate 57% (5 ov), 60% (10 ov), 62% (20 ov); scoring uplift about +5.5 to +6% at NORMAL; sim bowler quota; wear model; records via the game's own finish(); India T20I unaffected; layouts at 360x640, 390x780, 780x360, 768x1024, 1024x768, 1440x900; reduced motion; offline PWA reload; no JS errors. See `tests/`.
Not done: a full ball-by-ball live match to its result in headless mode (too slow at about 24 fps); live play was checked for a few real balls and the result and record paths were driven through the game's own `finish()`.


---

## Earlier versions
## World of Cricket — Ascension V71
Single-file browser cricket game (index.html) with PWA files. Deploy steps are in DEPLOY.md.
V66 adds a patch layer (`<script id="v66">`: per-ground art, stadium preview, ground card, graphics detail, AUTO PLAY, fielding stats, bowlers and bowler cards, AI captain, batting feel, quick net, card packs). V65 is a patch layer (`<script id="v65">`) on top of V64 plus small edits in the V55 (batter poses) and V62 (card, leaderboard) scripts.

V67 adds a patch layer (`<script id="v67">`): sprite-atlas spectators (skin, hair, caps, scarves, face paint), match-reactive crowd (wave, jumping on four/six/wicket, slump, last-over stillness), flags, SIX cards, six-ball highlight, big screen, horizon haze, rain with umbrellas, overcast, Stadium Detail (AUTO/LOW/MEDIUM/HIGH/ULTRA), Crowd Density slider and FPS counter (🏟 button, saved in `cp_v67`).

V68 adds `<script id="v68">`: baked ground detail (mowing stripes, dashed 30-yard circle, worn creases and footmarks, rope cushions, sightscreens, dugouts, night light shafts), commentary lines, career stats and achievements (`cp_v68`), graphics presets (Battery saver / Balanced / Ultra) and a test panel (time of day, weather) behind the ⚙ button.

V69 adds `<script id="v69">`: smarter bowling AI. Per ball it picks line and length from phase-based weighted tables (Powerplay / middle / death), adjusts for chase pace and the last 12 balls to that batter (no 4th repeat, setups after a bouncer, backs off a length that leaks boundaries), adds occasional loose balls, and scales accuracy and variety by a Bowling AI level (AUTO / EASY / NORMAL / HARD / EXPERT, saved in `cp_v69`). Field changes by phase with an on-screen tell. 🎯 button: level, debug overlay and a self-test (500 overs per level).

V70 adds `<script id="v70">` (settings in `cp_v70`): smarter AI bowling changes when you bat (phase and pitch suit, per-bowler form, quota, rest after an expensive over), a SETTLED batter eye (new batters slightly shaky, set batters time it better, a 3+ dot streak adds release power on lofted shots), a live PITCH MAP of the last six deliveries with length zones, a bounce ripple on the pitch, confetti / sparks / wicket flash, pressure and last-over vignettes, and FIFTY / CENTURY celebrations. Panel on the right has FX, EYE and BOWL toggles.

V71 adds `<script id="v71">` (settings in `cp_v71`), parts listed below. Everything is switchable from the pause menu (BROADCAST STRIP, AUTO REPLAY, FIELDER ANIM, STADIUM V2, EXTRA SHOTS, TIMING GRADES).
- Timing grades: VERY EARLY / EARLY / GOOD / PERFECT / LATE / VERY LATE from the real ball-to-bat time. They change contact quality, power, direction, lofting, edges and whether a six or four is possible.
- Shot fit: ball speed, line, length, bounce height, bowling type and batter position scale contact quality; wrong-shot mishits are possible.
- New shots (keys Q ramp, W upper cut, E slog sweep, T switch hit, Y late cut, plus the SHOTS panel): Ramp, Upper Cut, Slog Sweep, Switch Hit, Late Cut. Existing shots (scoop, reverse sweep etc.) are not duplicated. The HIT/AUTO button picks them when the ball suits them.
- MATCH MODES screen (menu tile): T20, ODI (50 overs, 3 powerplays, 10-over bowler cap), TEST (two innings each, follow-on, declaration, draw, 450-over match budget), TOURNAMENT (4/6/8 teams, round robin, points, NRR, semi-finals, final, winner screen, saved) and SERIES (best of 3/5, T20/ODI/Test, series score, saved). Existing modes, IPL and India T20I are unchanged and linked from the same screen. A SIM button simulates the rest of an innings; simulated parts are marked in the scorecard.
- Scorecards for every match (CARD button or C key): batters, dismissals, bowling figures, extras, fall of wickets.
- Human bowling: pick the bowler each over (name, type, figures, overs done, quota left), no back-to-back overs, quota enforced per format, auto-pick when one bowler is eligible.
- Third-umpire DRS screen using the recorded ball path: pitching, impact, projected path, stumps view, OUT / NOT OUT / UMPIRE'S CALL, review counter. When an AI batter is reviewed, the projection is estimated and the screen says so.
- Replay bar: pause/resume, timeline, speed (1/4x to 2x), cameras (auto, broadcast, side, bowler-end, stumps), ball trail and bat-impact ring from the recorded frames; automatic replays after wickets, fours and sixes (skippable).
- Fielders: eased acceleration/deceleration toward the real landing point, standing / jumping / one-handed / running / diving catches, dropped-catch reaction (only when God Mode forces a drop), ground fielding, boundary slides and boundary saves, recovery, return to position, celebrations. The animation is chosen from the already-resolved outcome; it never changes it.
- Stadium V2 (quality-scaled): roof, three tiers, team-coloured sections, flags, scrolling LED boards that flash on boundaries, floodlight glow at night; drops a level automatically if the frame rate stays low.
- Broadcast strip: current/required run rate, partnership, batter and bowler figures, new batter / new bowler lower-thirds, winner presentation with top batter and bowler.
