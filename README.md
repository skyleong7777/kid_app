# Making Chinese voices in the original style (v14.16)

The original lessons' voices were identified by comparing them with candidates (speaker embedding + MFCC/DTW):
- Mandarin: Google Translate voice, `gTTS(lang='zh-CN')`, normal speed (match 0.993, same length).
- Cantonese: Microsoft Edge voice `zh-HK-HiuGaaiNeural`, rate `-10%` (match 0.93; length 0.97 of the original).
Both services are blocked from the Claude workspace, so they run on a GitHub Actions runner:
1. Put this folder on a temporary branch `tts-gen` of the repo (never `main`), with `job.json` =
   `{"id":"...","tasks":[["zh-HK-HiuGaaiNeural","-10%","山"],["gtts:zh-CN","normal","眼睛"], ...]}`.
2. Push; the workflow writes MP3s + `out/index.json` and commits them back.
3. `git pull`, convert with `ffmpeg -ac 1 -ar 22050 -sample_fmt s16` to `src/audio/zy_*.wav` (Cantonese) / `zc_*.wav`
   (Mandarin), names = 'zy_'/'zc_' + md5(text)[:10], and update `src/zh_audio.json`.
4. Delete the temporary branch.
