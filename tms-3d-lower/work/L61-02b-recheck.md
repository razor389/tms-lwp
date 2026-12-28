# L61-02b · Standalone archive recheck

27 December 2026

**The footer defect is resolved.** I read both archives in memory and checked the new ZIP against the requested SHA-256 `9F0F30C027E55C7CA593543707437EC4F9AF0D448F3864FE32E91679C11C0445`.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Submitted archive](../review/2026-12-27-specialist.zip) | All members, especially HTML line 6325 | 3F2651835AD3 |
| [Final archive](../review/2026-12-27-specialist-final.zip) | All members and manifest | 9F0F30C027E5 |
| [Guide](../review/2026-12-27-specialist-guide.md) | Byte-identical to both copies of `README.md` | F56C9642524B |

In the final ZIP, the member `2026-12-27-publication-18.html` with the revised footer at line 6325 has SHA-256 `B86CA9A1A0386F5A0FC3A1DDEC526EFB799910FD11DA9EF4BC0DC8031E2EE1F4`.

The 27 member names and order agree. The only payload changes are the HTML footer link to `source/paper/main.tex` and the corresponding first digest in `SHA256SUMS`. All CRCs and all 26 listed digests pass. From the HTML directory the new path reaches the master. Its 22 inputs and relative style path resolve.

All 24 guide links and 873 HTML fragment links resolve uniquely. The only outbound links are the seven bibliography destinations. I repeated the static comparison of statement and equation numbers, normalized prose and math annotations. The guide, mathematical text and scope are unchanged. This closes the standalone navigation issue found in [L61-02](L61-02-package.md). External destinations, browser rendering, native TeX compilation and layout remain untested. No archive was extracted, edited or distributed.
