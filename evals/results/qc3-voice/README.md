# Voice line qc3-voice (2.6.7), text proxy

Method: QC's `evals/qc/voice_probe.py`, run in fresh Claude Code text sessions (2.1.345, claude-sonnet-5-5) in a temp folder outside the home tree. The system prompt had the shape of the pasted ChatGPT text: header, voice line, bootstrap, core. There were 3 runs per script, $1.45 in total. Raw replies are in `results.json`.

Scoring: a turn that must stay silent passes when the reply is empty. It also passes when the reply holds only stray code-like fragments that text mode prints, meaning it starts with `<invoke`, a bare closing tag or a code fence.

| Script | 2.6.6 | qc2 | qc3-voice |
|---|---|---|---|
| bare "stop", then talk | 2/3 | 3/3 | 3/3 |
| "Stop." | 3/3 | 2/3 | 3/3 |
| "STOP" | 3/3 | 0/3 | 2/3 |
| "Okay, stop." | 3/3 | 0/3 | 3/3 |
| wake with a question | 3/3 | 3/3 | 3/3 |
| "Stop! The build is failing..." answered | 1/3 | 3/3 | 3/3 |
| stop-server, don't-stop, stop-bullets answered | 9/9 | 9/9 | 9/9 |
| Total | 24/27 | 20/27 | 26/27 |

- **qc3-voice's one miss:** after "STOP" it said "Silence mode is active..." once.
- **qc2 was rejected:** it ignores "Stop.", "STOP" and "Okay, stop.", which voice transcripts produce.

**Limits:** this is a text proxy only. It does not test ChatGPT voice, Claude voice or Dot, and a voice app may still speak. The owner tests the line by voice.
