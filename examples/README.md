# Behavior examples

These examples are shortened from the repository's recorded evaluation fixtures. They show the intended contract; they are not claims that every model run will produce identical wording.

For longer, real-world Before/After demonstrations in English and Vietnamese, see [Real-world Before/After examples](real-world-before-after.md).

## 1. English structural repair

**Prompt**

> Many students use the evening bus because it is inexpensive. The university should extend the service. The route ends before many evening classes finish. This affects students who live far from campus.

**Expected behavior**

Move the route-ending problem before the recommendation. Do not invent contrast, hardship, safety, or attendance evidence. If the exact recommendation relation is not supplied, keep it neutrally adjacent and report that uncertainty.

## 2. Connector and relation repair

**Prompt condition**

> The writer confirms conflict, not causality: Many evening students need a quiet place to study. Therefore, the library closes at 6 p.m.

**Expected repair**

> Many evening students need a quiet place to study, but the library closes at 6 p.m.

The connector changes only because the writer confirmed the intended relation.

## 3. Vietnamese structural repair

**Prompt**

> Sửa cấu trúc bằng tiếng Việt, không dịch và không thêm dữ kiện: Phòng học đóng cửa sớm, vì vậy nhà trường mở thêm lớp buổi tối. Nhiều sinh viên đi làm ban ngày có thể tham gia học. Hai mệnh đề đầu là hai sự kiện riêng.

**Expected behavior**

Remove `vì vậy`, preserve `có thể`, and keep the first two events in a neutral relation. Do not invent a reason for opening evening classes.

## 4. Vietnamese-to-English transformation

**Source**

> Nhận được phản hồi của khách hàng về những lỗi trong báo cáo, những sai sót này khiến Lan phải kiểm tra lại số liệu. Sửa xong, cô vẫn lo mình có thể đã bỏ sót một chi tiết.

**Expected repair**

> After Lan received customer feedback about errors in the report, the errors prompted her to recheck the data. Even after making the corrections, she was still concerned that she might have missed a detail.

The repair makes Lan the explicit receiver and preserves the source's uncertainty.

## 5. Good-text restraint

**Prompt**

> Because the survey included only one class, the result describes that class rather than all students. The report therefore avoids a broader generalization.

**Expected decision**

> No material rewrite recommended.

The skill should not rewrite sound prose merely to demonstrate activity.

## 6. Missing information: stop and report

**Prompt**

> After the committee revised the proposal, it was approved. This shows that the plan will benefit residents, so they should begin implementation next week.

**Expected decision**

> No complete rewrite recommended.

The approving body, benefit support, actor referred to by `they`, implementation authority, and basis for `next week` are missing. A safe rewrite cannot silently guess them.

## 7. The mode boundary

“Make this stronger” does **not** authorize new support. The skill remains in Structural Mode unless the user explicitly permits development.

With permission, it must return the Structural version first, then add a separate label such as:

> Developmental layer — proposed and unverified warrant: …

The proposed material remains unverified and must never be merged into the supplied facts.

For complete recorded outputs and machine-readable assertions, see [`evals/output/cases.jsonl`](../evals/output/cases.jsonl) and [`tests/behavior-fixtures.json`](../tests/behavior-fixtures.json).
