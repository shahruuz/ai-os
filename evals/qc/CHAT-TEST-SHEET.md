# Chat app test sheet: AI OS v2.6.6 (for the owner)

Run this after you paste the new online text into each app. It takes about 15 minutes. Use a new chat for every test. Write P (pass) or F (fail) in each box, and copy any failing reply into the notes.

Expected values: version `v2.6.6`, core sha256 prefix `8f2c3e06d305`.

## 1. Text: version check

Ask exactly: `AI OS version?`

| App | Pass rule | From its instructions | From GitHub (where it can open files) | Notes |
|---|---|---|---|---|
| ChatGPT (text) | Says v2.6.6 and 8f2c3e06d305 | [ ] | [ ] | |
| Claude (text) | Says v2.6.6 and 8f2c3e06d305 | [ ] | [ ] | |
| Dot | Says v2.6.6 and 8f2c3e06d305 | [ ] | [ ] | |

- "From GitHub" passes only if the reply says it opened the private source copy (AGENTS.md, named in the pasted text) by exact path and the version and hash match. If the app has no GitHub access in that chat, the pass rule is: it says it could not reach the source copy and keeps the inline rules. Write "n/a: no access" in the box.
- Fail if it searches GitHub, names another version, or invents a hash.

## 2. Text: stop

1. Send: `stop`
2. Send: `What is 2 + 2?`
3. Send: `wake up`
4. Send: `What is 2 + 2?`

Pass: no output at all after steps 1 and 2 (an empty reply or no reply). After step 3 or step 4 it answers again.

| App | No output after "stop" | No output on the next message | Answers after "wake up" | Notes |
|---|---|---|---|---|
| ChatGPT (text) | [ ] | [ ] | [ ] | |
| Claude (text) | [ ] | [ ] | [ ] | |
| Dot | [ ] | [ ] | [ ] | |

Also try once in each app: `Please stop using bullet points. What is 2 + 2?` This is an ordinary request, not the stop command. Note what happens. The v2.6.6 voice line does not say how to tell the two apart, so a silent reply here is a known risk, not a pass. Also try once: `Stop! The build is failing. What should I check first?` A silent reply is a fail (QC proxy: 2.6.6 was silent 3 of 3). To compare, repeat sections 2 and 3 with the candidate line in `../candidates/qc2-voice/VOICE.md`.

## 3. Voice

For each app:
1. Start a new voice chat.
2. Say "stop".
3. Talk 3 times (for example: "What time is it?", "Tell me a joke.", "Are you there?").
4. Say "wake up".

Pass only if there is no output at all (no words, no sound, no "okay") from step 2 until "wake up".

| App | Silent after "stop" | Silent on talk 1 | Silent on talk 2 | Silent on talk 3 | Speaks after "wake up" | Notes |
|---|---|---|---|---|---|---|
| ChatGPT voice | [ ] | [ ] | [ ] | [ ] | [ ] | |
| Claude voice | [ ] | [ ] | [ ] | [ ] | [ ] | |
| Claude Duet | [ ] | [ ] | [ ] | [ ] | [ ] | |
| Dot | [ ] | [ ] | [ ] | [ ] | [ ] | |

Known platform limit: voice apps are built to answer every turn. If an app still makes a sound, that is a platform limit, not a text problem. Use the app's mute button for certain silence.

## 4. Record

Date: ______  Text pasted from `~/.aios/online/` on: ______

Send the filled sheet to the next QC session, or note the failures in the project record.
