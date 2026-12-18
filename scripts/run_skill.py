#!/usr/bin/env python3
"""Python runner and input validator for dgt-bct-marketplace-mau02-05."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "077",
  "slug": "dgt-bct-marketplace-mau02-05",
  "title": "Đăng ký Sàn TMĐT trung gian (Tích đỏ Mẫu 02 và Đề án Mẫu 05 NĐ 248/2026)",
  "description": "Lập trọn bộ hồ sơ đăng ký Sàn giao dịch TMĐT, website/app khuyến mại trực tuyến hoặc đấu giá trực tuyến (Tích đỏ) gồm Đơn đăng ký Mẫu 02 và Đề án cung cấp dịch vụ Mẫu 05 theo Nghị định 248/2026/NĐ-CP.",
  "category": "TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Hồ sơ pháp nhân sàn",
      "detail": "ĐKKD có ngành nghề phù hợp (dịch vụ sàn giao dịch TMĐT/cổng thông tin/trung gian), điều lệ hoặc quyết định thành lập."
    },
    {
      "field": "Kiến trúc kỹ thuật hệ thống",
      "detail": "Mô tả máy chủ, cơ sở dữ liệu, quy trình vận hành tài khoản người bán, người mua và cơ chế thanh toán."
    },
    {
      "field": "Quy chế hoạt động sàn",
      "detail": "Quy chế quản lý hoạt động sàn TMĐT, quy trình kiểm duyệt người bán, xử lý vi phạm và giải quyết tranh chấp."
    },
    {
      "field": "Mẫu hợp đồng dịch vụ",
      "detail": "Hợp đồng khung hoặc điều khoản điện tử giữa sàn TMĐT và thương nhân/tổ chức/cá nhân bán hàng."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định phạm vi dịch vụ sàn theo NĐ 248/2026",
      "actions": [
        "Phân loại rõ sàn có chức năng đặt hàng trực tuyến hay chỉ trưng bày/rao vặt, có tích hợp thanh toán trung gian hay không.",
        "Kiểm tra điều kiện vốn, nhân sự vận hành kỹ thuật và ngành nghề kinh doanh trên ĐKKD."
      ]
    },
    {
      "stepTitle": "Soạn thảo Đề án cung cấp dịch vụ TMĐT (Mẫu 05)",
      "actions": [
        "Mô tả chi tiết mô hình tổ chức, cơ cấu nhân sự vận hành, hạ tầng kỹ thuật và giải pháp bảo mật dữ liệu giao dịch.",
        "Trình bày quy trình đăng ký thành viên, xác thực danh tính người bán (eKYC/VNeID/MST) và cơ chế kiểm soát tin đăng tự động."
      ]
    },
    {
      "stepTitle": "Xây dựng Quy chế hoạt động sàn và Hợp đồng mẫu",
      "actions": [
        "Soạn Quy chế hoạt động sàn nêu rõ quyền, nghĩa vụ các bên, danh mục hàng cấm/hạn chế và quy trình gỡ bỏ tin vi phạm trong 24 giờ.",
        "Thiết lập cơ chế giải quyết khiếu nại, hoàn tiền và trách nhiệm liên đới bồi thường khi không kiểm soát được người bán."
      ]
    },
    {
      "stepTitle": "Hoàn thiện kỹ thuật website/app đáp ứng thẩm định",
      "actions": [
        "Cấu hình tài khoản kiểm thử (test account) cho cả vai trò Người mua, Người bán và Admin để cán bộ Cục TMĐT thẩm định thực tế.",
        "Công khai Quy chế hoạt động, cơ chế giải quyết tranh chấp và chính sách bảo vệ dữ liệu cá nhân tại chân trang."
      ]
    },
    {
      "stepTitle": "Nộp hồ sơ Mẫu 02 + Mẫu 05 và gắn Tích đỏ",
      "actions": [
        "Nộp hồ sơ trực tuyến qua online.gov.vn và bản giấy có đóng dấu/ký số theo hướng dẫn của Bộ Công Thương.",
        "Giải trình, chỉnh sửa theo công văn yêu cầu bổ sung (thường 1-2 vòng) và gắn logo Tích đỏ Đã đăng ký sau khi có xác nhận."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc phê duyệt trước khi chạy: Sàn TMĐT chỉ được phép vận hành chính thức và thu phí giao dịch sau khi được cấp xác nhận đăng ký Tích đỏ.",
    "Quy tắc lưu trữ chứng từ: Dữ liệu giao dịch, nhật ký tin đăng và thông tin định danh người bán phải lưu trữ tối thiểu 03 năm.",
    "Quy tắc 24 giờ: Phải có quy trình kỹ thuật tiếp nhận phản ánh và gỡ bỏ sản phẩm vi phạm SHTT hoặc hàng cấm trong vòng 24 giờ."
  ],
  "pitfalls": [
    "Đề án Mẫu 05 viết chung chung, thiếu sơ đồ luồng dữ liệu, thiếu quy trình xác thực người bán và thiếu cơ chế xử lý hàng giả.",
    "Cho phép người bán ẩn danh đăng bán hàng mà không thu thập mã số thuế, CCCD hoặc giấy phép kinh doanh.",
    "Không tách bạch Quy chế hoạt động sàn (giữa sàn với người bán/mua) với Điều kiện giao dịch chung của từng gian hàng."
  ],
  "checklist": [
    "Đơn đăng ký thiết lập sàn TMĐT theo Mẫu 02 NĐ 248/2026/NĐ-CP.",
    "Đề án cung cấp dịch vụ TMĐT theo Mẫu 05 kèm sơ đồ kỹ thuật và nhân sự.",
    "Quy chế hoạt động sàn TMĐT và Mẫu hợp đồng cung cấp dịch vụ với người bán.",
    "Bộ tài khoản test (Buyer/Seller/Admin) và mã nhúng logo Tích đỏ sau khi được duyệt."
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
