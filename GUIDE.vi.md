# Hướng dẫn: bộ skill này được thiết kế thế nào, và cách bạn tự mở rộng

## 1. Mô hình 3 tầng — cái gì được nạp khi nào

| Tầng | File | Khi nào Claude đọc | Để gì vào |
|---|---|---|---|
| Global | `~/.claude/CLAUDE.md` | Luôn luôn, mọi repo | Mindset, luật không thương lượng. Ngắn (< 50 dòng) vì luôn tốn token |
| Repo | `<repo>/CLAUDE.md` | Luôn luôn, trong repo đó | Lệnh build/test, luật domain (tiền, PII, model licence), scope commit |
| Skill | `~/.claude/skills/<tên>/` | Chỉ khi việc đang làm khớp `description` | Quy trình chi tiết, template, script |

Quy tắc chọn tầng: **"Có cần cho mọi câu trả lời không?"** Có → CLAUDE.md.
Chỉ khi làm việc X → skill. Chỉ đúng cho 1 repo → CLAUDE.md của repo đó.

Đây là lý do skill `henry-mindset-code` ở công ty bạn bị lệch: nội dung là
mindset luôn bật (đáng ra để ở CLAUDE.md), nhưng lại đóng gói thành skill
với description "áp dụng cho mọi việc" — skill không được thiết kế để luôn bật.

## 1b. Cài đặt

- Cài mới / cài lại từ đầu: `bash claude-setup-installer.sh`. Script ghi toàn
  bộ thư mục vào `~/code/claude-setup` (bản cũ được đổi tên thành `.bak-<thời gian>`),
  tạo symlink vào `~/.claude/`, rồi tự chạy thử `bootstrap.py`. CLAUDE.md và skill
  cũ (kể cả skill v1 `khanh-project-architecture`) được chuyển vào
  `~/.claude/backup-<thời gian>/`, nằm ngoài `skills/` nên Claude không nạp nữa.
- Sửa skill: sửa trong `~/code/claude-setup` là có hiệu lực ngay (symlink).
- Đưa `~/code/claude-setup` lên GitHub; máy mới chỉ cần clone + `./install.sh`.

## 2. Giải phẫu một skill

```
project-bootstrap/
├── SKILL.md        # frontmatter + quy trình chính (< ~150 dòng)
├── references/     # kiến thức chi tiết, chỉ đọc khi SKILL.md chỉ tới
├── assets/         # file mẫu được COPY ra (template), không phải để đọc
└── scripts/        # code chạy việc có tính tất định (copy file, kiểm tra)
```

- `name`: kebab-case, trùng tên thư mục.
- `description`: **phần quan trọng nhất**. Claude chỉ thấy dòng này khi quyết
  định có mở skill hay không. Viết = *làm gì* + *khi nào dùng* + các từ khoá
  người dùng hay nói ("commit", "where should this go", "microservice").
- Thân SKILL.md: quy trình theo bước, luật kèm lý do, chỉ đường tới references.
- References chỉ 1 tầng: SKILL.md → reference. Không reference → reference.

## 3. Vì sao chia 3 skill thay vì 1

- Mỗi skill một việc → description rõ → kích hoạt đúng lúc. Một skill
  "mọi thứ về project" sẽ hoặc không bao giờ kích hoạt, hoặc kích hoạt lung tung.
- Claude có thể nạp nhiều skill cùng lúc (bootstrap gọi tới git-workflow,
  architecture-evolution) → mỗi skill nhỏ, ghép lại được.
- Bạn sửa luật commit mà không đụng tới luật kiến trúc.

## 4. Luật viết skill (rút ra từ bản v1)

1. **Chỉ viết thứ AI không tự biết.** "KISS", "think before code" Claude đã
   biết → tốn token. Thứ AI không biết: quyết định của *bạn*, ngưỡng cụ thể,
   tên scope, layout bạn chọn, ví dụ đúng/sai từ repo thật của bạn.
2. **Mỗi luật có "why".** Có why thì Claude (và bạn) biết khi nào được phá luật.
   Đây là cách chống "best practice mù quáng".
3. **Luật domain không vào skill global.** "Tiền là integer" là luật của repo
   payment → repo CLAUDE.md. Đó là lỗi lớn nhất của bản v1.
4. **Việc tất định → script.** Copy template, kiểm tra commit, tìm file lớn:
   script làm đúng 100%, AI làm thì lúc đúng lúc sai.
5. **Bảng và checklist hơn đoạn văn.** Dễ quét, khó hiểu sai.
6. **Ví dụ thật.** `git-workflow/references/examples.md` dùng commit thật từ
   repo của bạn — hiệu quả hơn 10 dòng mô tả.

## 5. Kiểm tra skill có hoạt động không

| Prompt thử | Kỳ vọng |
|---|---|
| "audit this repo" | mở project-bootstrap, chạy `bootstrap.py --dry-run` |
| "commit my changes" | mở git-workflow, đề xuất chia commit trước khi commit |
| "should OCR be a separate service?" | mở architecture-evolution, hỏi bằng chứng/metric |
| "explain this regex" | KHÔNG mở skill nào |

Nếu skill không mở khi cần → sửa `description` (thêm từ khoá bạn hay nói).
Nếu mở khi không cần → thu hẹp description.

## 6. Cách mở rộng theo thời gian

- Claude sai cùng một kiểu **2 lần** → thêm 1 luật (kèm why) vào đúng skill.
- Bạn đưa ra một quyết định kiến trúc → viết ADR trong repo; nếu nó lặp lại
  ở nhiều repo → nâng thành luật trong skill.
- SKILL.md vượt ~150 dòng → chuyển phần chi tiết sang `references/`.
- Thấy một quy trình lặp lại ≥ 3 lần → skill mới. Ứng viên tiếp theo:
  `api-design` (REST conventions, error format, pagination, idempotency key),
  `testing-strategy`, `incident-runbook`, `llm-feature` (prompt versioning, eval).
- Repo này là dotfiles của bạn: commit mọi thay đổi theo chính `git-workflow`.
  Public nó lên GitHub — đây là portfolio cho thấy bạn nghĩ như senior.

## 7. Liên hệ với mục tiêu senior

| Năng lực senior | Nằm ở đâu trong bộ này |
|---|---|
| Ra quyết định có trade-off, ghi lại được | ADR, architecture-evolution |
| Biết khi nào KHÔNG làm (không over-engineer) | signals "move down", "cheaper fixes" |
| Thiết kế ranh giới module/service | layouts, migration playbook |
| Đặt chuẩn cho team | chính bộ skill + form repo + CI gate |
| Lịch sử thay đổi đọc được | git-workflow |

Bài tập: tự viết skill thứ 4 `api-design` theo đúng mục 2–4, rồi nhờ Claude
review với tiêu chí ở mục 4.

## 8. Lấy gì từ `henry-mindset-code`, bỏ gì — và vì sao

Tiêu chí: một dòng chỉ được nằm trong `~/.claude/CLAUDE.md` (luôn tốn token)
nếu nó **làm Claude hành xử khác đi** so với mặc định.

| Ý trong henry | Quyết định | Lý do |
|---|---|---|
| Hỏi khi chưa rõ, phác thảo trước khi code | Giữ (plan 2–4 dòng, 2 options) | Thay đổi hành vi: Claude dừng lại cho bạn chọn → bạn học được trade-off |
| Không chạy theo best practice mù quáng | Giữ | Mindset cốt lõi của bạn |
| Bản nhỏ nhất chạy được trước | Giữ | Hợp với speedrun dự án |
| Hiểu vì sao code được viết vậy trước khi sửa | Giữ | Đúng vấn đề bạn gặp ở dự án công ty lớn, thiếu design |
| Boy Scout rule | Giữ, có giới hạn | Dọn nhỏ ở commit riêng; refactor lớn phải đề xuất trước |
| KISS, debug có hệ thống, root cause, ownership 2 năm | Bỏ khỏi CLAUDE.md | Claude đã làm mặc định → chỉ tốn token |
| Git Flow (`develop`, `release/*`) | Không theo mặc định | Bạn làm solo → trunk-based; repo nào dùng Git Flow sẵn thì theo repo |
| Code review là học hỏi | Rút gọn trong `git-workflow` | Làm solo nên chỉ giữ phần tự review |

Phần mới, không có trong henry nhưng quan trọng nhất với bạn: **"Make me
understand"** và chế độ `learn` / `ship` theo từng repo. Lý do: rủi ro lớn
nhất của bạn không phải code xấu, mà là code do AI viết mà bạn không giải
thích được khi phỏng vấn.
