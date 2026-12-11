# CONTAMINATED: do not use for arm comparisons

These runs used a folder under the home directory. Claude Code loaded the owner's global ~/.claude/CLAUDE.md (AI OS core and private profile) into every arm, including A and C. Within-run comparisons of AI OS skills (B0, B, B8, B9) shared the same leak; comparisons with A and C are invalid. Clean reruns: C1, C2.
