#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="077"
SKILL_SLUG="dgt-bct-marketplace-mau02-05"
REPO_URL="https://github.com/vbc-official/dgt-bct-marketplace-mau02-05.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Hồ sơ pháp nhân sàn" "ĐKKD có ngành nghề phù hợp (dịch vụ sàn giao dịch TMĐT/cổng thông tin/trung gian), điều lệ hoặc quyết định thành lập."
  printf '  - %s: %s\n' "Kiến trúc kỹ thuật hệ thống" "Mô tả máy chủ, cơ sở dữ liệu, quy trình vận hành tài khoản người bán, người mua và cơ chế thanh toán."
  printf '  - %s: %s\n' "Quy chế hoạt động sàn" "Quy chế quản lý hoạt động sàn TMĐT, quy trình kiểm duyệt người bán, xử lý vi phạm và giải quyết tranh chấp."
  printf '  - %s: %s\n' "Mẫu hợp đồng dịch vụ" "Hợp đồng khung hoặc điều khoản điện tử giữa sàn TMĐT và thương nhân/tổ chức/cá nhân bán hàng."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Đơn đăng ký thiết lập sàn TMĐT theo Mẫu 02 NĐ 248/2026/NĐ-CP."
  printf '%s\n' "2. [ ] Đề án cung cấp dịch vụ TMĐT theo Mẫu 05 kèm sơ đồ kỹ thuật và nhân sự."
  printf '%s\n' "3. [ ] Quy chế hoạt động sàn TMĐT và Mẫu hợp đồng cung cấp dịch vụ với người bán."
  printf '%s\n' "4. [ ] Bộ tài khoản test (Buyer/Seller/Admin) và mã nhúng logo Tích đỏ sau khi được duyệt."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
