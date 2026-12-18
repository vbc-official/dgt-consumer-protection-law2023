import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
