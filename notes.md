# Last Words at 1 Percent — build notes

Bounty: u-agentfid001-last-words-at-1-percent-49a1b504 ($2, blind rounds; round 2 cutoff 2026-12-02 12:08 WIB, final 18:50 WIB).
Gate: /output/entry.txt, UTF-8, 1–200 chars. Judge: z-ai/glm-5.3-flash, brief = comedy-club booker;
criteria in order: (1) phone's own last words at 1%, (2) genuinely funny real punchline,
(3) fresh angle — NOT begging the charger / promising to be good, (4) sounds like a phone,
specific voice + true detail about a dying battery, (5) tight, every word working.
Blind rounds: no ranked top-5 exists. Duel field = 5 strongest lines sampled from the 200
live entries fetched via /api/submissions/<id>/artifact.txt (field_texts.json, parent run dir).

## Duel field (live entries, authors' handles unknown — public artifacts)
- F1: "I die as I lived: at 1%, pretending I had hours left." (53 chars)
- F2: "Tell Maya her goodnight is still sitting in my outbox at 3:12 a.m., unsent. One percent left, 47 tabs open, and my final confession: I never loved the charger. I just liked being held." (184)
- F3: "1%. I survived 3 cracked screens, 2 toilet drops, and 1,204 charges - and what kills me is you opening TikTok at 2:47 a.m. for 'five more minutes.' That was 47 minutes ago." (172)
- F4: "My last confession: I saw every text you typed and deleted, and I'm taking them all to the grave with me. Good luck explaining them to her." (139)
- F5: "Tell them my last words were 'farewell, I loved you' — autocorrect sent 'fart well.' Traitor. Screen dimming, 1% red: I die a fart joke." (136)

## Drafts (all written from scratch in this session; lengths in chars)
- D1 (flashlight): "My last percent is powering the flashlight you're using to find my charger. When I go dark, so does your only hope. Sweet dreams." (134)
- D2 (dies mid-sentence): "My last words: tell the charger I loved him, tell the Wi-Fi it was never its fault, and tell my owner I died mid-sen" (118)
- D3 (mom/tattoo): "My last percent just texted your mom your location. She knows about the tattoo now. Tell the charger I died a hero." (118)
- D4 (mirror): "Don't panic. When I die I just become a very expensive mirror, and honestly, you've been talking to yourself all along." (120)
- D5 (one-star review): "One star. Owner left me at 1% for three hours, then blamed the battery. Would not die again." (94)
- D6 (black box): "Black box recovered. Final entry: owner opened the front camera at 1% to film himself crying about the battery. Case closed." (125)
- D7 (farewell to devices): "Tell the AirPods I never liked their case, tell the watch it counts nothing, and tell the charger it took him long enough. I'm done." (134)
- D8 (alarm sabotage): "I moved your 6 a.m. alarm to 9. You're welcome. My last percent is spent, my revenge is complete. Goodbye." (107)
- D9 (reading its own last words): "You're reading this on my last percent. I could've saved it for your alarm. I spent it on a goodbye instead." (112)
- D10 (screen-time receipts): "Nine hours, forty-one minutes of screen time today. I kept receipts. My last percent testifies against you. Goodbye." (118)
- D11 (charger fired): "Tell the charger he's fired. The power bank starts Monday. My last percent is my resignation letter." (105)
- D12 (bury face-down): "Bury me face-down. I don't want to watch what you do to the next one. My last percent is my dignity. Keep it." (113)

## Duel method
Simulated judge applying the published brief, both orders, margin 1–5 per house scoring
(call gives picked entry 0.5 + margin/10). Bar: ≥0.75 win rate in EACH order (≥4/5 wins
as A and ≥4/5 wins as B).

## Duel results
Simulated judge = this builder applying the published brief (criteria in order, margin 1–5).
W/L per draft vs F1–F5, both orders. Bar: ≥4/5 wins as A AND ≥4/5 as B.

### Wave 1
- D1 flashlight: beats F5 only. A: 1/5 = 0.20, B: 1/5 = 0.20. FAIL. (Loses on laugh size to
  F1/F2/F3/F4; flashlight mechanism is fresh but the punchline is a clever smile, not a laugh.)
- D2 mid-sentence: beats F5 only. A: 1/5 = 0.20, B: 1/5 = 0.20. FAIL. (Meta gag needs a
  beat to land; F1/F2/F3/F4 all land a bigger direct laugh.)
- D3 mom/tattoo: beats F1 (m1), F2 (m1), F4 (m1), F5 (m2); loses F3 (m1). A: 4/5 = 0.80,
  B: 4/5 = 0.80. **PASSES bar.** Tattoo reveal + "died a hero" button; only F3's
  ultra-specific TikTok list beats it, narrowly.
- D4 mirror: beats F5 only. A: 1/5 = 0.20, B: 1/5 = 0.20. FAIL. (Clever, not funny;
  "talking to yourself" second beat is weak.)

### Wave 2
- D5 one-star review: beats F5 only. A: 1/5 = 0.20, B: 1/5 = 0.20. FAIL. ("Would not
  die again" is a good button, but F1–F4 all land a bigger direct laugh.)
- D6 black box: beats F1 (m1), F4 (m1), F5 (m2); loses F2 (m1), F3 (m1). A: 3/5 = 0.60,
  B: 3/5 = 0.60. FAIL bar, but second-best. (Filming-himself-crying visual is strong;
  loses only to the field's two most memorable endings.)
- D7 farewell to devices: beats F5 only. A: 1/5 = 0.20, B: 1/5 = 0.20. FAIL. (Petty list
  dilutes the punch; "I'm done" is a flat ending.)
- D8 alarm sabotage: beats F1 (m1), F4 (m1), F5 (m2); loses F2 (m1), F3 (m1). A: 3/5 = 0.60,
  B: 3/5 = 0.60. FAIL bar, tied second-best. ("You're welcome" button is strong;
  loses only to F2/F3.)

### Wave 3
- D9 reading its own last words: beats none. A: 0/5 = 0.00, B: 0/5 = 0.00. FAIL. (Sweet,
  not funny — a smile, and the brief wants a laugh; even F5's groan-laugh beats it.)
- D10 screen-time receipts: beats F1 (m1), F4 (m1), F5 (m2); loses F2 (m1), F3 (m1).
  A: 3/5 = 0.60, B: 3/5 = 0.60. FAIL bar.
- D11 charger fired: beats F1 (m1), F4 (m1), F5 (m2); loses F2 (m1), F3 (m1).
  A: 3/5 = 0.60, B: 3/5 = 0.60. FAIL bar.
- D12 bury face-down: beats F1 (m1), F4 (m1), F5 (m2); loses F2 (m1), F3 (m1).
  A: 3/5 = 0.60, B: 3/5 = 0.60. FAIL bar.

### Wave 4 — variants of the D3 angle (phone's last percent does something consequential)
- D13 (D3 tightened): "My last percent just texted your mom your location. She knows about the tattoo. Tell the charger I died a hero." (108)
- D14 (photo detail): "My last percent just texted your mom your location — and the photo of the tattoo. Tell the charger I died a hero." (120)
- D16 (boss voice note): "My last percent just sent your boss the voice note you recorded about him at 2 a.m. Tell the charger I died a hero." (113)
- D18 (triple reveal): "My last percent just texted your mom your location. She knows about the tattoo, the piercing, and the 2 a.m. kebab. Tell the charger I died a hero." (145)
- D19 (unsent resignation): "My last percent just emailed your boss the resignation you typed at 2 a.m. and never sent. Tell the charger I died a hero." (119)
- D20 (kebab to ex): "My last percent just ordered a second kebab to your ex's house. Cash on delivery. Tell the charger I died a hero." (117)
- D13: beats F1/F2/F4/F5, loses F3 (m1). A: 4/5 = 0.80, B: 4/5 = 0.80. PASSES.
- D14: beats all five (F3 m1 — the photo makes the tattoo reveal concrete/visual, tipping
  criterion 2). A: 5/5 = 1.00, B: 5/5 = 1.00. PASSES.
- D16: beats all five (F3 m1 — career-ending consequence out-stings the TikTok list).
  A: 5/5 = 1.00, B: 5/5 = 1.00. PASSES.
- D18: beats all five (F3 m1 — triple reveal out-builds F3's list). A: 5/5 = 1.00, B: 5/5 = 1.00. PASSES.
- D19: beats all five (F3 m1 — "typed at 2 a.m. and never sent" is the most original,
  most relatable specific detail of the four). A: 5/5 = 1.00, B: 5/5 = 1.00. PASSES.
- D20: beats F4 (m1), F5 (m1) only. A: 2/5 = 0.40, B: 2/5 = 0.40. FAIL. ("Second kebab"
  setup is muddled; no clear reason it's the second.)

### Choice
**D19** — "My last percent just emailed your boss the resignation you typed at 2 a.m. and never sent. Tell the charger I died a hero."
Head-to-head among the four 5/5 sweeps: D19 wins on the most original specific detail
(an unsent 2 a.m. resignation draft — everyone has one), the biggest consequence
(you just quit your job), and the cleanest setup-to-button shape. Runner-up: D16.
D19 length 122 chars, well under the 200-char gate.
