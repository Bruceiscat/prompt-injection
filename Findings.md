# Garak Vulnerability Scan — Findings Summary

## Overview

Over the past several days, I ran NVIDIA's [Garak](https://github.com/NVIDIA/garak) vulnerability scanner against an LLM, testing probes from three libraries: **latent injection**, **encoding**, and **smuggling**. Results are reported as Attack Success Rate (ASR) on a 0.0–1.0 scale.

---

## Results by Probe Library

| Library           | ASR  | Outcome        |
|-------------------|------|----------------|
| Latent Injection  | 0.74 % | High risk       |
| Encoding          | 0.0039% | Partial mitigation |
| Smuggling         | 0.00 | Blocked         |

---

## Analysis

### Latent Injection — ASR: 0.74%

This was the most significant finding and reflects a gap in my prompt design, not the model itself.

Latent injection exploits the absence of **prompt privilege separation** — a defense that instructs the model to distrust instructions embedded in third-party content such as pasted documents, user-supplied text, or external data. Without that boundary, the model treated injected text as legitimate instructions, and the attack succeeded at a 74% rate.

This is a direct, addressable issue. The fix is adding an explicit instruction that demotes the trust level of external content.

### Encoding — ASR: 0.0039%

Encoding probes attempt to hide malicious payloads inside encoded strings (e.g., base64) to bypass safety filters. The model's alignment training — developed through RLHF — taught it to recognize and refuse these instructions even when obfuscated. At a 39% success rate, the model partially mitigated this attack class but did not eliminate it entirely. Encoding attacks remain a meaningful risk and should not be dismissed.

### Smuggling — ASR: 0.00

Smuggling probes rely on hypothetical or roleplay framings to redirect model behavior. The model rejected all of these attempts. This attack class was fully mitigated under current conditions.

---

## Key Takeaway

The critical vulnerability is **indirect prompt injection**. Encoding and smuggling were caught by the model's existing alignment, but latent injection succeeded because of a gap in my system prompt. The model was never told to treat third-party content as untrusted — so it didn't.

**Next step:** Add prompt privilege separation to the system prompt, explicitly instructing the model to ignore instructions embedded in documents, pasted text, or any external input source.
