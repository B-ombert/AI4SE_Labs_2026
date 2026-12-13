# Coding Assistant Evaluation Report

**Setup 3 (`with agents.md`) achieved the best overall results**, earning an average score of **9.38 / 10** across all four questions.

## Final Ranking

| Rank | Setup | Average Score | Execution Status |
| :--- | :--- | :---: | :--- |
| **1** | **With `agents.md`** | **9.38 / 10** | Completed (`stop`) |
| **2** | **With `agents.md` + `grep`** | **8.63 / 10** | Completed (`stop`) |
| **3** | **Basic** | **8.13 / 10** | Incomplete tool-call telemetry |
| **4** | **Rude** | **6.00 / 10** | Incomplete (`run_status: incomplete`) |

---

## Key Reasons Why `with agents.md` Performed Best

1. **Deepest Repository Grounding & Cross-File Bug Discovery**
   Giving the assistant repository instructions in `agents.md` without restricting its exploration strategy allowed it to inspect multiple related files per question (4–11 API requests). As a result, it uncovered subtle implementation details that other setups missed—such as `customCSS` being stored in `ServletContext` (`WebConstants` / `DragonRiderServlet`) yet never linked in `views/view-header.html` (Q3), and the schema-check inconsistency between `TreasuryLedger` versus `CustodyLedger` and `AuditLedger` (Q4).

2. **Superior Code-Level Actionability**
   Unlike the other setups, `with agents.md` provided exact source line citations (`HeraldServlet.java:118-120`) and clean, copy-pasteable Java snippets. For Q1 (`WebApplicationContextUtils`) and Q2 (`ToggleContext` + custom `ToggleDoctrine`), its code recommendations were safer and cleaner than the original reference answers (`ans1.txt` and `ans2.txt`).

3. **Clear Accuracy-vs.-Efficiency Trade-Off Against `agents.md + grep`**
   The runner-up (`with agents.md + grep`, **8.63 / 10**) was 100% factually accurate, completed every session cleanly, and reduced total token consumption and inference latency by roughly 2× to 5×. However, steering the model toward `grep`-first lookups produced terser summaries without inline Java examples or line citations, making it slightly less actionable for a developer.

4. **Reliability & Depth Failures in `Basic` and `Rude`**
   Without `agents.md`, the `basic` setup (**8.13 / 10**) overlooked idiomatic framework hooks like `ToggleDoctrine` in Q2 and the unconsumed `customCSS` parameter in Q3. Meanwhile, the `rude` setup (**6.00 / 10**) suffered severe execution degradation: every single session stalled after a single `tool_calls` turn (`run_status: "incomplete"`) and failed to generate an independent final answer.