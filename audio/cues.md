# SS Princess Sophia - soundtrack cue sheet

All sound is original: synthesized in numpy/scipy by `sfx_gen.py` / `instruments.py`, placed by `sfx.py` / `music.py`, mixed by `mix.py`.
Voice = `voice/voice.wav`, gain only (no EQ, no compression, no pitch).

## Files
| file | content |
|---|---|
| `mix.wav` | final mix, 48 kHz, stereo, 24-bit, 2,920,628 samples = 60.846 s |
| `stem_voice.wav` / `stem_music.wav` / `stem_sfx.wav` | stems at mix gain (they sum to the mix before the master limiter) |

## Master loudness (own BS.1770-4 meter)
- Integrated **-14.0 LUFS**, true peak **-1.2 dBTP**, LRA 2.7 LU, max momentary -8.8 LUFS, max short-term -12.2 LUFS
- Stems: voice -13.7 LUFS, music -24.6 LUFS, sfx -30.6 LUFS (voice gain +6.50 dB, same gain on every stem)
- Master limiter (4x oversampled look-ahead, ceiling -1.2 dBTP): max gain reduction 4.72 dB, active (>0.1 dB) on 19.71 % of samples, >0.5 dB on 8.90 %

ffmpeg ebur128 cross-check:
```
Summary:
  Integrated loudness:
    I:         -14.0 LUFS
    Threshold: -24.1 LUFS
  Loudness range:
    LRA:         2.7 LU
    Threshold: -34.1 LUFS
    LRA low:   -15.5 LUFS
    LRA high:  -12.9 LUFS
  True peak:
    Peak:       -1.2 dBFS
```

## Voice on top: per-section loudness (LUFS, integrated per stem, at mix gain)
bed = music + sfx. margin = voice - bed (integrated over the section). speech median / p10 = median and 10th percentile of the 400 ms momentary margin (voice - bed) over windows centred on spoken words.

| section (shots) | time s | voice | music | sfx | bed | margin LU | speech median LU | speech p10 LU |
|---|---|---|---|---|---|---|---|---|
| hook | 0.00-5.07 | -13.1 | -22.6 | -43.1 | -22.7 | 9.6 | 9.0 | 6.8 |
| setting | 5.07-12.49 | -12.7 | -23.2 | -30.7 | -23.3 | 10.6 | 10.2 | 3.5 |
| action | 12.49-16.26 | -12.5 | -22.7 | -41.9 | -22.7 | 10.1 | 10.3 | 4.1 |
| burst (dropout) | 16.26-29.80 | -13.7 | -24.4 | -30.3 | -26.2 | 12.5 | 14.8 | 4.9 |
| return | 29.80-36.11 | -14.1 | -26.1 | -38.9 | -25.9 | 11.8 | 12.6 | 5.5 |
| bowl | 36.11-49.28 | -14.4 | -25.9 | -29.1 | -24.7 | 10.3 | 9.7 | 4.2 |
| consequence | 49.28-54.40 | -14.4 | -24.9 | -42.1 | -24.8 | 10.4 | 9.6 | 3.8 |
| callback | 54.40-60.85 | -14.9 | -26.2 | -38.9 | -26.3 | 11.4 | 11.8 | 7.0 |

## Music map (original march, Bb major, 120 bpm: quarter note = footfall)
Music target per section, LU under the voice (after a -3 dB speech duck keyed from words.json): hook -9.5, setting -10.5, action -10.0, return -12.0, bowl -11.5, consequence -10.5, callback -11.0. Applied section gains (dB): hook -12.0, setting -7.9, action -7.6, return -8.8, bowl -10.1, consequence -9.4, callback -10.6, dropout -7.6.

Rides (music only, dB): 4.60-5.10 s -3.0, 15.80-16.30 s -4.0, 56.80-57.30 s -3.0 - so quiet sentence-final words stay on top and the band blooms in the gaps after them.

| time s | frame | music |
|---|---|---|
| 0.00 | 0 | hook: theme A1-A2 tutti, 7 whistlers, tuba/after-beats/snare; snare fill 3.0-3.95 under 'killed eight people.' |
| 6.90 | 207 | setting: theme A1-A2 light (glock + fife, tuba on 1/3, horns on 2/4, light snare) |
| 8.40 | 252 | full band: theme A3-A4 (cymbal) under the great vat holding thousands of barrels of porter |
| 16.00 | 480 | action: soft oompah as Crick watches the hoop, snare roll crescendo into the dead stop |
| 18.10 | 543 | DEAD STOP on the burst - music silent through the burst, the wave and the deadpan |
| 42.35 | 1270 | warm return: pad Bb - Eb/Bb - Bb - F7, soft low brass, vibes on 'Luckily, the brewery survived...' |
| 54.50 | 1635 | balloon: music-box theme A1 over the balloon analogy |
| 57.00 | 1710 | consequence: march returns soft, 6 whistlers, theme A1-A2 |
| 63.40 | 1902 | callback: relaxed swung version, laid-back vibes melody, walking pizzicato bass, brushes |
| 67.20 | 2016 | final Bb chord on 'drowned in beer', rings out, faded to silence at 67.60 |

## SFX events
Level convention: every EVENT has a naive level (LU vs the voice stem, as the event's max momentary loudness); applied = naive - 6 dB (standard mix rule) + distance/intensity offsets. BEDS are integrated loudness, not reduced. 'mix LUFS' = the event's max momentary loudness in the final mix (voice stem = -13.7 LUFS integrated).

| # | time s | frame | cue | what | naive LU | applied LU | mix LUFS | pan |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.0 | amb_farm (bed, integrated) | cold canal air: wind, sea, distant gulls (hook-setting) | -29 | -29.0 | -42.7 | +0.00 |
| 2 | 5.067 | 152.0 | family_murmur | passengers murmur on deck | -10 | -16.0 | -29.7 | +0.00 |
| 3 | 16.263 | 487.9 | amb_blast (bed, integrated) | snowstorm wind and sea rumble bed (grounding-wait) | -18 | -18.0 | -31.7 | +0.00 |
| 4 | 16.263 | 487.9 | impact_boom | reef impact boom, then quiet | -12 | -18.0 | -31.7 | +0.00 |
| 5 | 16.263 | 487.9 | release_clank | grounding crash on Vanderbilt Reef | -10 | -16.0 | -29.7 | +0.00 |
| 6 | 19.018 | 570.5 | warning_clank | ship held on reef: hull clank | -7 | -13.0 | -26.7 | +0.00 |
| 7 | 24.425 | 732.8 | fall_whistle | rescue ships in heavy seas whoosh | -6 | -12.0 | -25.7 | +0.00 |
| 8 | 29.803 | 894.1 | amb_farm2 (bed, integrated) | quiet sea returns (luckily-analogy-memorial) | -30 | -30.0 | -43.7 | +0.00 |
| 9 | 32.742 | 982.3 | hands_strain | wind and tide strain whoosh | -10 | -16.0 | -29.7 | +0.00 |
| 10 | 36.106 | 1083.2 | cat_bell | toy boat clink in bathtub | -16 | -22.0 | -35.7 | +0.20 |
| 11 | 36.106 | 1083.2 | empty_swell | bathtub water swell | -10 | -16.0 | -29.7 | +0.00 |
| 12 | 39.328 | 1179.8 | empty_pop | toy boat settling soft pop | -5 | -11.0 | -24.7 | +0.00 |
| 13 | 39.328 | 1179.8 | squeeze_creak | hull timbers creak on the reef | -9 | -15.0 | -28.7 | +0.00 |
| 14 | 42.692 | 1280.8 | exploded_hit | storm lifts ship: wave and hull groan | -6 | -12.0 | -25.7 | +0.00 |
| 15 | 44.192 | 1325.8 | house_wreck | heavy sea against the hull | -5 | -11.0 | -24.7 | +0.00 |
| 16 | 46.652 | 1399.6 | chickens_gone | hushed memorial murmur | -13 | -19.0 | -32.7 | +0.00 |
| 17 | 46.652 | 1399.6 | doors_smash | hushed sea, memorial quiet | -5 | -11.0 | -24.7 | +0.00 |
| 18 | 49.279 | 1478.4 | survived_clank | reef light / memorial quiet clanks | -11 | -17.0 | -30.7 | +0.00 |
| 19 | 54.402 | 1632.1 | crater_steps | footsteps by the memorial | -16 | -22.0 | -35.7 | +0.00 |
| 20 | 55.202 | 1656.1 | theatre_step | quiet footstep 2/3 by the memorial | -16 | -22.0 | -35.7 | +0.20 |
| 21 | 56.002 | 1680.1 | theatre_step | quiet footstep 3/3 by the memorial | -16 | -22.0 | -35.7 | +0.00 |
| 22 | 59.946 | 1798.4 | final_chime | soft triangle chime on the final chord | -12 | -18.0 | -31.7 | +0.30 |
