#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
