# Detectors

The scanner uses case-insensitive regular expressions over Solidity source, not AST or control-flow analysis. Each match records a detector ID, severity, source line, and short context.

| Detector | Signals | Severity | Caveat |
| --- | --- | --- | --- |
| `blacklist_honeypot` | blacklist, blocked, or denylist identifiers | High | A blacklist may be legitimate compliance functionality; verify whether transfer paths enforce it and who controls it. |
| `unrestricted_mint` | a function name containing `mint` | Critical | The name alone does not establish missing authorization. Inspect modifiers and checks; the prototype intentionally errs on the side of flagging. |
| `pause_trading` | pause/trading state identifiers | High | Pause controls can be legitimate; inspect authorization, scope, and unpause behavior. |
| `unbounded_fee` | identifiers containing fee or tax | High | A name match says nothing about bounds or actual use. Review setters, caps, and transfer math. |

Regex scanning can miss obfuscated, inherited, or indirect behavior and can flag comments or benign code. Findings require manual validation. Slither adds independent static-analysis findings when installed. Neither method proves safety or exploitability.
