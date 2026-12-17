# Independent scoring of test B: what was fixed before the final runs

Written 17 December 2026, 00:54 UTC. No final lineage had been run, and the study's plan was not yet public.

- **Scorer:** `rescore.cpp`, SHA-256 `13a2b458375fa24859ad553c789d58f14a00cfb419ed08553c884bf593025015`. It was written by the reviewing session from the definitions of the worlds and the improver language. The study's own scorer had not been read.
- **Check:** on 60 random improvers and all five problem kinds, it gave the same 300 results as the study's engine (`crosscheck.cpp`, which needs the study's code). This ran random improvers on the three sealed kinds. Only the number of matches was looked at, not the scores.
- **Hidden seed:** the final improvers will be scored on worlds drawn from a secret seed. SHA-256 of the file holding it: `658c39664e220674fa18aca6ec17a22ecdb82e8496d169af9bd4d5f4b33564e2`. The file will be published with the results.

Limit: both sessions are the same AI model on the same server. This guards against coding errors and tuning to the test seeds. It is not outside replication.
