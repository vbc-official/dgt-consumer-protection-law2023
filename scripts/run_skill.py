#!/usr/bin/env python3
"""Python runner and input validator for dgt-consumer-protection-law2023."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "091",
  "slug": "dgt-consumer-protection-law2023",
  "title": "Rà soát tuân thủ Luật Bảo vệ quyền lợi người tiêu dùng trên nền tảng số",
  "description": "Kiểm toán toàn diện nền tảng số, website/app bán hàng và sàn TMĐT theo Luật Bảo vệ quyền lợi người tiêu dùng 2023 và Nghị định 55/2024/NĐ-CP, bao gồm điều khoản hợp đồng mẫu, giao dịch từ xa và nhóm khách hàng dễ bị tổn thương.",
  "category": "TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Bộ Điều khoản & Hợp đồng mẫu",
      "detail": "Terms of Service, Điều kiện giao dịch chung, Chính sách đổi trả/hoàn tiền và Chính sách bảo hành."
    },
    {
      "field": "Quy trình giao dịch từ xa",
      "detail": "Luồng đặt hàng, xác nhận, hủy đơn, hoàn tiền và cung cấp thông tin trước khi ký kết hợp đồng."
    },
    {
      "field": "Cơ chế giải quyết khiếu nại",
      "detail": "Hotline, kênh chat, quy trình tiếp nhận và thời hạn phản hồi khiếu nại của người tiêu dùng."
    },
    {
      "field": "Quy mô nền tảng số",
      "detail": "Số lượng tài khoản người dùng hoạt động hằng năm để xác định có thuộc nhóm Nền tảng số lớn hay không."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Rà soát loại bỏ các điều khoản vô hiệu theo Điều 25 Luật BVQLNTD",
      "actions": [
        "Kiểm tra Điều kiện giao dịch chung để loại bỏ điều khoản loại trừ trách nhiệm của doanh nghiệp, hạn chế quyền khiếu nại hoặc tự ý thay đổi giá/điều kiện bất lợi cho khách.",
        "Đảm bảo ngôn ngữ rõ ràng, cỡ chữ tối thiểu dễ đọc (không giấu điều khoản bất lợi trong chữ nhỏ)."
      ]
    },
    {
      "stepTitle": "Kiểm tra nghĩa vụ cung cấp thông tin trong giao dịch từ xa",
      "actions": [
        "Xác minh khách hàng được cung cấp đầy đủ thông tin về hàng hóa, tổng chi phí, phương thức thanh toán, thời hạn giao hàng và quyền hủy bỏ giao dịch trước khi xác nhận.",
        "Kiểm tra cơ chế hoàn tiền: nếu giao hàng không đúng thỏa thuận hoặc chậm quá thời hạn, khách có quyền hủy hợp đồng và nhận lại tiền trong thời hạn luật định."
      ]
    },
    {
      "stepTitle": "Đánh giá nghĩa vụ riêng của Nền tảng số / Nền tảng số trung gian lớn",
      "actions": [
        "Kiểm tra nghĩa vụ công khai tiêu chí xếp hạng tìm kiếm/gợi ý sản phẩm (nếu có trả phí quảng cáo để lên top phải gắn nhãn Tài trợ/Quảng cáo).",
        "Thiết lập kho lưu trữ thông tin người bán và báo cáo định kỳ về kiểm duyệt nội dung, xử lý tài khoản vi phạm (nếu là nền tảng số lớn)."
      ]
    },
    {
      "stepTitle": "Thiết lập cơ chế bảo vệ người tiêu dùng dễ bị tổn thương",
      "actions": [
        "Xây dựng kênh ưu tiên tiếp nhận và giải quyết khiếu nại cho người cao tuổi, người khuyết tật, phụ nữ mang thai hoặc trẻ em.",
        "Loại bỏ các thiết kế giao diện gây hiểu nhầm hoặc ép buộc mua hàng ngoài ý muốn."
      ]
    },
    {
      "stepTitle": "Lập báo cáo tuân thủ và cập nhật tài liệu công khai",
      "actions": [
        "Xuất bảng đánh giá từng điều khoản (Compliant/Non-compliant) kèm đề xuất sửa đổi văn bản pháp lý.",
        "Thực hiện đăng ký Hợp đồng theo mẫu/ĐKGD chung với cơ quan quản lý cạnh tranh và bảo vệ người tiêu dùng nếu thuộc danh mục bắt buộc."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc giải thích có lợi cho người tiêu dùng: Nếu điều khoản trong hợp đồng mẫu có cách hiểu khác nhau, phải giải thích theo hướng có lợi cho người tiêu dùng.",
    "Quy tắc minh bạch xếp hạng: Mọi vị trí ưu tiên hiển thị do trả tiền quảng cáo trên sàn/nền tảng số phải được gắn nhãn phân biệt rõ ràng với kết quả tự nhiên.",
    "Quy tắc hoàn tiền giao dịch từ xa: Khi người tiêu dùng hủy hợp đồng hợp pháp do lỗi của bên bán, bên bán phải hoàn trả tiền đã thanh toán theo đúng thời hạn cam kết/luật định."
  ],
  "pitfalls": [
    "Ghi điều khoản Hàng mua rồi miễn đổi trả với mọi trường hợp (kể cả hàng lỗi do nhà sản xuất) - điều khoản này bị vô hiệu theo luật.",
    "Áp dụng cơ chế tự động gia hạn gói thuê bao (auto-renewal) mà không thông báo trước cho khách hàng trước kỳ gia hạn.",
    "Không tách bạch kết quả tìm kiếm trả phí quảng cáo (Sponsored) với kết quả tìm kiếm tự nhiên."
  ],
  "checklist": [
    "Báo cáo kiểm toán tuân thủ Luật Bảo vệ quyền lợi người tiêu dùng 2023 và NĐ 55/2024/NĐ-CP.",
    "Bản sửa đổi Điều kiện giao dịch chung / Điều khoản sử dụng đã loại bỏ các điều khoản vô hiệu.",
    "Quy trình tiếp nhận, ưu tiên xử lý khiếu nại và hoàn tiền trong giao dịch từ xa.",
    "Checklist minh bạch thuật toán xếp hạng/quảng cáo và bảo vệ nhóm khách hàng dễ bị tổn thương."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
