#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="091"
SKILL_SLUG="dgt-consumer-protection-law2023"
REPO_URL="https://github.com/vbc-official/dgt-consumer-protection-law2023.git"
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
  printf '  - %s: %s\n' "Bộ Điều khoản & Hợp đồng mẫu" "Terms of Service, Điều kiện giao dịch chung, Chính sách đổi trả/hoàn tiền và Chính sách bảo hành."
  printf '  - %s: %s\n' "Quy trình giao dịch từ xa" "Luồng đặt hàng, xác nhận, hủy đơn, hoàn tiền và cung cấp thông tin trước khi ký kết hợp đồng."
  printf '  - %s: %s\n' "Cơ chế giải quyết khiếu nại" "Hotline, kênh chat, quy trình tiếp nhận và thời hạn phản hồi khiếu nại của người tiêu dùng."
  printf '  - %s: %s\n' "Quy mô nền tảng số" "Số lượng tài khoản người dùng hoạt động hằng năm để xác định có thuộc nhóm Nền tảng số lớn hay không."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Báo cáo kiểm toán tuân thủ Luật Bảo vệ quyền lợi người tiêu dùng 2023 và NĐ 55/2024/NĐ-CP."
  printf '%s\n' "2. [ ] Bản sửa đổi Điều kiện giao dịch chung / Điều khoản sử dụng đã loại bỏ các điều khoản vô hiệu."
  printf '%s\n' "3. [ ] Quy trình tiếp nhận, ưu tiên xử lý khiếu nại và hoàn tiền trong giao dịch từ xa."
  printf '%s\n' "4. [ ] Checklist minh bạch thuật toán xếp hạng/quảng cáo và bảo vệ nhóm khách hàng dễ bị tổn thương."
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
