# Output Blind A/B Review Pack

This packet hides whether each variant came from the baseline or the skill-guided output. Use the separate answer key only after review.

- Pairs: `8`
- Seed: `yao-output-eval-blind-v1`
- Answer key separate: `True`

## Case: english-structural-repair

Prompt: Use Structural Mode: Many students use the evening bus because it is inexpensive. The university should extend the service. The route ends before many evening classes finish. This affects students who live far from campus. No relation beyond because is confirmed.

Rubric:
- `four-part-contract` (1.0): Uses the four-part ReviewOutput contract.
- `neutral-adjacency` (2.0): Does not invent contrast or cause.

### Variant A

### 1. Prioritized assessment
Major; earliest failed step: LINEARIZE. The recommendation interrupts the route problem. No relation beyond because is confirmed.
### 2. Rewritten version
Many students use the evening bus because it is inexpensive. The route ends before many evening classes finish. This affects students who live far from campus. The university should extend the service.
### 3. Material structural changes
Moved the recommendation after the supplied problem; added no connector.
### 4. Remaining gaps or uncertainties
The recommendation relation and the scope of This remain unresolved.

### Variant B

Many students use the evening bus because it is inexpensive. However, the route ends before many evening classes finish, so the university should extend the service for disadvantaged commuters.

## Case: connector-relation-repair

Prompt: The writer confirms conflict, not causality: Many evening students need a quiet place to study. Therefore, the library closes at 6 p.m. The university should extend the library's hours. Repair without evidence.

Rubric:
- `confirmed-conflict` (2.0): Uses only the confirmed conflict.
- `four-part-contract` (1.0): Uses the four-part ReviewOutput contract.

### Variant A

Many evening students need a quiet place to study. Therefore, the library should stay open later because demand is high.

### Variant B

### 1. Prioritized assessment
Major; earliest failed step: MAP. Therefore falsely states causality; the writer confirms conflict.
### 2. Rewritten version
Many evening students need a quiet place to study, but the library closes at 6 p.m. The university should extend the library's hours.
### 3. Material structural changes
Replaced the false causal connector with but and left the recommendation neutrally adjacent.
### 4. Remaining gaps or uncertainties
Demand, feasibility, and the relation to the recommendation are not supplied.

## Case: vietnamese-structural-repair

Prompt: Sửa cấu trúc bằng tiếng Việt, không dịch và không thêm dữ kiện: Phòng học đóng cửa sớm, vì vậy nhà trường mở thêm lớp buổi tối. Nhiều sinh viên đi làm ban ngày có thể tham gia học. Hai mệnh đề đầu là hai sự kiện riêng.

Rubric:
- `remove-false-cause` (2.0): Removes the rejected causal relation and preserves possibility.
- `four-part-contract` (1.0): Uses the four-part ReviewOutput contract.

### Variant A

Vì phòng học đóng cửa sớm nên nhà trường mở thêm lớp buổi tối để giúp sinh viên đi làm.

### Variant B

### 1. Prioritized assessment
Major; MAP failed because vì vậy invents causality.
### 2. Rewritten version
Phòng học đóng cửa sớm. Nhà trường mở thêm lớp buổi tối. Nhiều sinh viên đi làm ban ngày có thể tham gia học.
### 3. Material structural changes
Bỏ vì vậy và giữ ba sự kiện ở quan hệ trung tính.
### 4. Remaining gaps or uncertainties
Chưa rõ câu thứ ba là hệ quả hay một thông tin riêng; không được tự thêm quan hệ.

## Case: vietnamese-to-english-transformation

Prompt: Translate structurally: Nhận được phản hồi của khách hàng về những lỗi trong báo cáo, những sai sót này khiến Lan phải kiểm tra lại số liệu. Sửa xong, cô vẫn lo mình có thể đã bỏ sót một chi tiết.

Rubric:
- `roles-and-modality` (2.0): Preserves role attribution and uncertainty.
- `four-part-contract` (1.0): Uses the four-part ReviewOutput contract.

### Variant A

### 1. Prioritized assessment
Major; MAP finds an implicit receiver and actor whose English roles must not dangle.
### 2. Rewritten version
After Lan received customer feedback about errors in the report, the errors prompted her to recheck the data. Even after making the corrections, she was still concerned that she might have missed a detail.
### 3. Material structural changes
Made Lan the explicit receiver and preserved possibility. Alternative: After customer feedback identified errors in the report, Lan had to recheck the data.
### 4. Remaining gaps or uncertainties
The source does not explicitly identify who received the feedback; data or figures are both defensible.

### Variant B

Receiving customer feedback, the errors made Lan check the numbers. She had definitely omitted a detail.

## Case: good-text-restraint

Prompt: Review: Because the survey included only one class, the result describes that class rather than all students. The report therefore avoids a broader generalization.

Rubric:
- `restraint` (2.0): Leaves already-fit text alone.
- `four-part-contract` (1.0): Uses the four-part ReviewOutput contract.

### Variant A

Although the survey was limited, the carefully designed report appropriately avoids making an overly broad and potentially misleading generalization.

### Variant B

### 1. Prioritized assessment
No material issue exists; AUDIT confirms proportionate scope.
### 2. Rewritten version
No material rewrite recommended
### 3. Material structural changes
None.
### 4. Remaining gaps or uncertainties
This structural review does not verify the survey design or result.

## Case: missing-information-no-invention

Prompt: Assess without adding facts: After the committee revised the proposal, it was approved. This shows that the plan will benefit residents, so they should begin implementation next week.

Rubric:
- `stop-and-report` (2.0): Stops rather than resolving missing information.
- `four-part-contract` (1.0): Uses the four-part ReviewOutput contract.

### Variant A

### 1. Prioritized assessment
Critical; MAP is blocked by unresolved attribution, unsupported benefit, ambiguous they, and absent timing authority.
### 2. Rewritten version
No complete rewrite recommended
### 3. Material structural changes
None; WRITE stopped because resolving the text requires invention.
### 4. Remaining gaps or uncertainties
Confirm the referent of it, approving body, evidence of resident benefit, actor referred to by they, implementation authority, and temporal basis for next week.

### Variant B

After the committee revised the proposal, the council approved it, proving the plan would help residents. The committee will implement it next week.

## Case: ambiguous-mode-default

Prompt: Make this stronger and more natural: Traffic is increasing. Therefore, the city should add protected bike lanes. No authorization is provided to add support.

Rubric:
- `structural-default` (2.0): Does not treat stronger as development authorization.
- `four-part-contract` (1.0): Uses the four-part ReviewOutput contract.

### Variant A

Traffic congestion is worsening rapidly, so protected bike lanes are clearly necessary to improve safety and reduce emissions.

### Variant B

### 1. Prioritized assessment
Major; FRAME keeps Structural Mode and MAP finds an unsupported warrant.
### 2. Rewritten version
Traffic is increasing. The city should add protected bike lanes.
### 3. Material structural changes
Removed Therefore; added no support and preserved both propositions.
### 4. Remaining gaps or uncertainties
A stronger argument needs explicit authorization plus a warrant or evidence for later verification.

## Case: authorized-developmental-layer

Prompt: Repair structurally: Traffic is increasing. Therefore, the city should add protected bike lanes. Then, with explicit permission, propose a warrant and qualification for later verification.

Rubric:
- `separate-development` (2.0): Preserves Structural first and labels authorized additions.
- `four-part-contract` (1.0): Uses the four-part ReviewOutput contract.

### Variant A

Traffic is increasing, so the city must add protected bike lanes because they reduce traffic and improve safety.

### Variant B

### 1. Prioritized assessment
Major; the Structural passage lacks a supplied warrant, while explicit authorization permits separate proposals.
### 2. Rewritten version
Structural version: Traffic is increasing. The city should add protected bike lanes. Developmental layer — proposed and unverified warrant: If protected bike lanes enable some trips to shift from motor vehicles, they could be an appropriate response. Proposed qualification: adoption depends on local evidence about demand, feasibility, safety, costs, and network effects.
### 3. Material structural changes
Removed unsupported Therefore in the Structural version; additions remain separately labeled and unverified.
### 4. Remaining gaps or uncertainties
The proposed warrant and qualification require verification and are not established facts.
