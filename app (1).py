"""
AI Credit Affordability Assistant
Research MVP — master's dissertation on responsible borrowing.
Multi-language: EN / RU / UZ  |  Step-by-step navigation  |  Correct calculations
"""

import streamlit as st
import math
from datetime import date, timedelta

st.set_page_config(
    page_title="AI Credit Affordability Assistant",
    page_icon="💳",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ═══════════════════════════════════════════════════════════════
# TRANSLATIONS
# ═══════════════════════════════════════════════════════════════
LANG = {
    "en": {
        "app_title": "AI Credit Affordability Assistant",
        "app_sub": "Responsible borrowing · Salary-aware analysis · Research MVP",
        "intro_h": "Check if this credit is affordable before your next salary",
        "intro_p": "This research MVP helps you understand whether a new credit may fit your income, expenses, current debt and salary date. No data is stored.",
        "badge_data": "🔒 No personal data",
        "badge_uzs": "🇺🇿 UZS only",
        "badge_mvp": "🔬 Research MVP",
        "badge_bank": "🏦 Not a bank decision",
        "badge_score": "📊 Explainable scoring",
        "btn_start": "Start →",
        "lang_screen_title": "Choose language",
        # Steps
        "step_labels": ["Intro", "Credit", "Income", "Control", "Expenses", "Result"],
        "step_credit": "💳 Credit Details",
        "step_income": "💰 Income & Salary",
        "step_control": "🔍 Control & Transparency",
        "step_expenses": "🧾 Expenses",
        "step_result": "📊 Result",
        "btn_next": "Next →",
        "btn_back": "← Back",
        "btn_calc": "🔍 Analyse Affordability",
        # Credit fields
        "credit_title": "Credit Details",
        "credit_desc": "Enter the credit you are considering. All values in UZS.",
        "f_amount": "Credit amount (UZS)",
        "f_term": "Term (months)",
        "f_rate": "Annual interest / fee rate (%)",
        "f_rate_hint": "Leave as 0 if unknown — payment will be split equally.",
        "f_pay_date": "First payment date",
        "f_know_monthly": "Do you already know your monthly payment?",
        "f_know_monthly_yes": "Yes — I know it",
        "f_know_monthly_no": "No — estimate it for me",
        "f_monthly_amt": "Your monthly payment (UZS)",
        "f_know_total": "Do you know the total repayment amount?",
        "f_know_total_yes": "Yes — I know it",
        "f_know_total_no": "No — estimate it",
        "f_total_amt": "Total repayment amount (UZS)",
        "f_purpose": "Is this credit for:",
        "f_purpose_ess": "Essential / important need",
        "f_purpose_non": "Non-urgent / discretionary purchase",
        "f_new_for_old": "Is this new credit needed to repay another credit?",
        # Income fields
        "income_title": "Income & Salary",
        "income_desc": "Use only your own money — do not include credit limits or borrowed funds.",
        "f_income": "Monthly income / salary (UZS)",
        "f_salary_date": "Expected next salary date",
        "f_own_bal": "Current own available balance (UZS) — optional",
        "f_stability": "Does your salary usually arrive on the expected date?",
        "f_stab_1": "Stable — always on time",
        "f_stab_2": "Sometimes 1–3 days late",
        "f_stab_3": "Often delayed",
        "f_stab_4": "Irregular income",
        "f_existing_q": "Do you already have other monthly credit payments?",
        "f_existing_amt": "Total existing monthly credit payments (UZS)",
        "f_buffer": "Minimum balance to keep after all payments (UZS) — optional",
        # Control fields
        "control_title": "Control & Transparency",
        "control_desc": "These questions come from research on responsible borrowing.",
        "f_penalty": "Do you understand what fees/penalties apply if you miss a payment?",
        "f_delay": "Could you still make this payment if salary is delayed by 3 days?",
        "f_separation": "Will your own money and borrowed money be clearly separated?",
        "f_autopay": "Will the payment be taken automatically from your account?",
        "yes": "Yes", "no": "No", "not_sure": "Not sure",
        # Expenses fields
        "exp_title": "Expenses Before Next Salary",
        "exp_desc": "Essential expenses are always included in the calculation.",
        "f_housing": "Housing / rent (UZS)",
        "f_food": "Food & daily needs (UZS)",
        "f_transport": "Transport (UZS)",
        "f_other_ess": "Other essential expenses (UZS)",
        "f_one_off_q": "Do you expect a large one-off expense before next salary?",
        "f_one_off_amt": "One-off expense amount (UZS)",
        "flex_label": "Flexible Expenses (optional)",
        "flex_desc": "Adding these helps provide more specific recommendations.",
        "f_entertain": "Entertainment (UZS)",
        "f_shopping": "Shopping (UZS)",
        "f_subs": "Subscriptions (UZS)",
        "f_sport": "Sport / hobbies (UZS)",
        # Validation errors
        "v_credit": "Please enter the credit amount.",
        "v_term": "Please select the credit term (months).",
        "v_income": "Please enter your monthly income.",
        "v_paydate": "Please select the first payment date.",
        "v_saldate": "Please select your next salary date.",
        "v_incomplete": "Please complete the required fields to receive a result.",
        # Result labels
        "res_title_low": "Looks Manageable",
        "res_title_mod": "Review Recommended",
        "res_title_high": "Consider Delaying",
        "res_title_crit": "Critical Pressure Warning",
        "res_level_low": "Low Pressure / Manageable",
        "res_level_mod": "Moderate Pressure / Review Recommended",
        "res_level_high": "High Pressure / Consider Delaying",
        "res_level_crit": "Critical Pressure / Strong Warning",
        "res_text_low": "Based on the entered data, this credit appears more manageable.",
        "res_text_mod": "This credit may be possible, but some factors create noticeable pressure.",
        "res_text_high": "This credit may be difficult to manage without changes.",
        "res_text_crit": "This credit may create critical financial pressure.",
        "score_label": "Pressure Score",
        "summary_title": "Financial Summary",
        "m_credit": "Credit Amount",
        "m_monthly": "Est. Monthly Payment",
        "m_total": "Total Repayment",
        "m_income": "Monthly Income",
        "m_essential": "Essential Expenses",
        "m_existing": "Existing Monthly Payments",
        "m_left": "Money Left After Payments & Expenses",
        "m_flex": "Flexible Expenses",
        "m_pti": "New Payment / Income",
        "m_tdti": "Total Debt / Income",
        "timing_label": "Payment Timing",
        "timing_score": "Timing Risk Score",
        "timing_before": "Payment BEFORE salary ❌",
        "timing_same": "Payment SAME day as salary ⚠️",
        "timing_after": "Payment AFTER salary ✅",
        "shortage_msg": "Your required expenses and payments exceed your available money by",
        "ai_title": "Assistant Analysis",
        "ai_sub": "Explainable scoring — based only on what you entered",
        "ai_drivers": "Key Risk Drivers",
        "ai_no_drivers": "No major risk drivers detected from the entered data.",
        "rec_title": "💡 Recommendation",
        "rec_low": "Based on the entered data, this credit looks more manageable. Still, check official terms, total repayment, and payment date before confirming.",
        "rec_mod": "This credit may be possible, but some factors create pressure. Review the terms, reduce the amount, move the payment date after salary, or reduce flexible expenses.",
        "rec_high": "This credit may be difficult to manage without changes. It is better to delay, reduce the amount, or adjust the payment date.",
        "rec_crit": "This credit may create critical financial pressure. Taking it now is risky. You should not rely on this tool alone and should seek professional financial guidance if the situation is urgent.",
        "rec_timing": "Move the payment date to after your salary — this directly reduces timing pressure.",
        "rec_total": "Check the official total repayment amount from the lender before confirming.",
        "rec_flex": "Reducing flexible expenses by up to {0} could improve your remaining balance.",
        "rec_tdti": "Review all your monthly debt payments together, not only this new credit.",
        "rec_new_old": "Taking credit to repay another credit adds risk. Explore restructuring instead.",
        "rec_pti": "Your new payment is {0}% of income — consider a smaller amount or longer term.",
        "rec_actions": "Specific actions:",
        "breakdown_title": "🔢 Score Breakdown",
        "wi_title": "🔧 What-If Scenarios",
        "wi_tip": "Adjust one variable at a time to see how it would change your situation.",
        "wi_amt_title": "💰 Smaller Credit Amount",
        "wi_amt_desc": "What if you borrow less?",
        "wi_term_title": "📅 Longer Term",
        "wi_term_desc": "What if you extend the term?",
        "wi_flex_title": "✂ Reduce Flexible Expenses",
        "wi_flex_desc": "What if you cut discretionary spending?",
        "wi_income_title": "📈 Extra Income",
        "wi_income_desc": "What if you receive additional income before payment?",
        "wi_recalc": "Recalculate →",
        "wi_term_warn": "⚠ Longer term may reduce monthly pressure but increase total cost.",
        "wi_buffer_ok": "✓ Now above comfort buffer!",
        "wi_before": "✗ Still before salary — timing risk remains.",
        "wi_same": "⚠ Same day as salary — some risk remains.",
        "wi_after": "✓ Payment after salary — timing risk removed.",
        "disclaimer": "⚠ Research disclaimer",
        "disclaimer_text": "This tool is a research MVP for a master's dissertation on responsible borrowing. It does NOT provide financial advice, does not approve or reject credit, does not represent any bank, and does not store personal data. Always consult official lender documentation and a qualified financial adviser before making borrowing decisions.",
        "btn_restart": "🔄 Start Over",
        "above_buffer": "✓ You remain above your comfort buffer of {0}.",
        "below_buffer": "You would be {0} below your target comfort buffer of {1}.",
    },

    "ru": {
        "app_title": "ИИ-Ассистент Кредитной Доступности",
        "app_sub": "Ответственное заимствование · Анализ с учётом зарплаты · Исследовательский MVP",
        "intro_h": "Проверьте, доступен ли кредит до следующей зарплаты",
        "intro_p": "Этот исследовательский MVP помогает понять, подходит ли новый кредит под ваш доход, расходы, текущий долг и дату зарплаты. Данные не сохраняются.",
        "badge_data": "🔒 Без личных данных",
        "badge_uzs": "🇺🇿 Только UZS",
        "badge_mvp": "🔬 Исследовательский MVP",
        "badge_bank": "🏦 Не банковское решение",
        "badge_score": "📊 Прозрачная оценка",
        "btn_start": "Начать →",
        "lang_screen_title": "Выберите язык",
        "step_labels": ["Введение", "Кредит", "Доход", "Контроль", "Расходы", "Результат"],
        "step_credit": "💳 Данные кредита",
        "step_income": "💰 Доход и зарплата",
        "step_control": "🔍 Контроль и прозрачность",
        "step_expenses": "🧾 Расходы",
        "step_result": "📊 Результат",
        "btn_next": "Далее →",
        "btn_back": "← Назад",
        "btn_calc": "🔍 Анализировать доступность",
        "credit_title": "Данные кредита",
        "credit_desc": "Введите кредит, который вы рассматриваете. Все значения в UZS.",
        "f_amount": "Сумма кредита (UZS)",
        "f_term": "Срок (месяцев)",
        "f_rate": "Годовая ставка / комиссия (%)",
        "f_rate_hint": "Оставьте 0, если неизвестно — платёж разделится поровну.",
        "f_pay_date": "Дата первого платежа",
        "f_know_monthly": "Вы уже знаете ежемесячный платёж?",
        "f_know_monthly_yes": "Да — я знаю",
        "f_know_monthly_no": "Нет — рассчитайте за меня",
        "f_monthly_amt": "Ваш ежемесячный платёж (UZS)",
        "f_know_total": "Вы знаете общую сумму выплат?",
        "f_know_total_yes": "Да — я знаю",
        "f_know_total_no": "Нет — рассчитайте",
        "f_total_amt": "Общая сумма выплат (UZS)",
        "f_purpose": "Этот кредит:",
        "f_purpose_ess": "На важную / необходимую цель",
        "f_purpose_non": "На несрочную / необязательную покупку",
        "f_new_for_old": "Этот новый кредит нужен для погашения другого кредита?",
        "income_title": "Доход и зарплата",
        "income_desc": "Используйте только собственные деньги — не включайте кредитные лимиты.",
        "f_income": "Ежемесячный доход / зарплата (UZS)",
        "f_salary_date": "Ожидаемая дата следующей зарплаты",
        "f_own_bal": "Текущий собственный баланс (UZS) — необязательно",
        "f_stability": "Ваша зарплата обычно приходит в ожидаемую дату?",
        "f_stab_1": "Стабильно — всегда вовремя",
        "f_stab_2": "Иногда задерживается на 1–3 дня",
        "f_stab_3": "Часто задерживается",
        "f_stab_4": "Нерегулярный доход",
        "f_existing_q": "У вас есть другие ежемесячные платежи по кредитам?",
        "f_existing_amt": "Общий размер существующих платежей (UZS)",
        "f_buffer": "Минимальный остаток после всех платежей (UZS) — необязательно",
        "control_title": "Контроль и прозрачность",
        "control_desc": "Эти вопросы основаны на исследованиях ответственного заимствования.",
        "f_penalty": "Вы понимаете, какие штрафы применяются при пропуске платежа?",
        "f_delay": "Сможете ли вы сделать платёж, если зарплата задержится на 3 дня?",
        "f_separation": "Ваши собственные и заёмные деньги будут чётко разделены?",
        "f_autopay": "Платёж будет списываться автоматически со счёта?",
        "yes": "Да", "no": "Нет", "not_sure": "Не уверен(-а)",
        "exp_title": "Расходы до следующей зарплаты",
        "exp_desc": "Обязательные расходы всегда включаются в расчёт.",
        "f_housing": "Жильё / аренда (UZS)",
        "f_food": "Продукты и ежедневные нужды (UZS)",
        "f_transport": "Транспорт (UZS)",
        "f_other_ess": "Другие обязательные расходы (UZS)",
        "f_one_off_q": "Ожидаете ли вы крупный разовый расход до следующей зарплаты?",
        "f_one_off_amt": "Сумма разового расхода (UZS)",
        "flex_label": "Гибкие расходы (необязательно)",
        "flex_desc": "Добавление этих данных помогает дать более конкретные рекомендации.",
        "f_entertain": "Развлечения (UZS)",
        "f_shopping": "Покупки (UZS)",
        "f_subs": "Подписки (UZS)",
        "f_sport": "Спорт / хобби (UZS)",
        "v_credit": "Пожалуйста, введите сумму кредита.",
        "v_term": "Пожалуйста, выберите срок кредита.",
        "v_income": "Пожалуйста, введите ваш ежемесячный доход.",
        "v_paydate": "Пожалуйста, выберите дату первого платежа.",
        "v_saldate": "Пожалуйста, выберите дату следующей зарплаты.",
        "v_incomplete": "Заполните обязательные поля для получения результата.",
        "res_title_low": "Выглядит управляемо",
        "res_title_mod": "Рекомендуем проверить",
        "res_title_high": "Рассмотрите откладывание",
        "res_title_crit": "Критическая нагрузка",
        "res_level_low": "Низкое давление / Управляемо",
        "res_level_mod": "Умеренное давление / Проверьте условия",
        "res_level_high": "Высокое давление / Рассмотрите откладывание",
        "res_level_crit": "Критическое давление / Серьёзное предупреждение",
        "res_text_low": "По введённым данным этот кредит выглядит более управляемым.",
        "res_text_mod": "Кредит возможен, но некоторые факторы создают заметное давление.",
        "res_text_high": "Этот кредит может быть сложно обслуживать без изменений.",
        "res_text_crit": "Этот кредит может создать критическую финансовую нагрузку.",
        "score_label": "Индикатор давления",
        "summary_title": "Финансовая сводка",
        "m_credit": "Сумма кредита",
        "m_monthly": "Ежемесячный платёж",
        "m_total": "Общая выплата",
        "m_income": "Ежемесячный доход",
        "m_essential": "Обязательные расходы",
        "m_existing": "Существующие платежи",
        "m_left": "Остаток после платежей и расходов",
        "m_flex": "Гибкие расходы",
        "m_pti": "Платёж / доход",
        "m_tdti": "Долг / доход",
        "timing_label": "Время платежа",
        "timing_score": "Оценка временного риска",
        "timing_before": "Платёж ДО зарплаты ❌",
        "timing_same": "Платёж в ДЕНЬ зарплаты ⚠️",
        "timing_after": "Платёж ПОСЛЕ зарплаты ✅",
        "shortage_msg": "Ваши расходы и платежи превышают доступные деньги на",
        "ai_title": "Анализ ассистента",
        "ai_sub": "Прозрачная оценка — только на основе введённых данных",
        "ai_drivers": "Ключевые факторы риска",
        "ai_no_drivers": "По введённым данным серьёзных факторов риска не обнаружено.",
        "rec_title": "💡 Рекомендация",
        "rec_low": "По введённым данным этот кредит выглядит более управляемым. Всё равно проверьте официальные условия, общую сумму выплат и дату платежа.",
        "rec_mod": "Кредит возможен, но некоторые факторы создают давление. Проверьте условия, рассмотрите уменьшение суммы или перенос даты платежа после зарплаты.",
        "rec_high": "Этот кредит может быть сложно обслуживать. Лучше отложить, уменьшить сумму или изменить дату платежа.",
        "rec_crit": "Кредит может создать критическую финансовую нагрузку. Брать его сейчас рискованно. Обратитесь за профессиональной финансовой консультацией.",
        "rec_timing": "Перенесите дату платежа после зарплаты — это напрямую снизит временной риск.",
        "rec_total": "Уточните у кредитора общую сумму выплат перед подтверждением.",
        "rec_flex": "Сокращение гибких расходов на {0} улучшит ваш остаток.",
        "rec_tdti": "Рассмотрите все ежемесячные платежи по долгам вместе, а не только новый кредит.",
        "rec_new_old": "Брать новый кредит для погашения старого добавляет риск. Рассмотрите реструктуризацию.",
        "rec_pti": "Ваш новый платёж составляет {0}% дохода — рассмотрите меньшую сумму или более длительный срок.",
        "rec_actions": "Конкретные действия:",
        "breakdown_title": "🔢 Разбивка оценки",
        "wi_title": "🔧 Сценарии «а что если»",
        "wi_tip": "Измените одну переменную, чтобы увидеть её влияние.",
        "wi_amt_title": "💰 Меньшая сумма кредита",
        "wi_amt_desc": "Что если взять меньше?",
        "wi_term_title": "📅 Более длительный срок",
        "wi_term_desc": "Что если продлить срок?",
        "wi_flex_title": "✂ Сократить гибкие расходы",
        "wi_flex_desc": "Что если сократить необязательные расходы?",
        "wi_income_title": "📈 Дополнительный доход",
        "wi_income_desc": "Что если получить доп. доход до платежа?",
        "wi_recalc": "Пересчитать →",
        "wi_term_warn": "⚠ Более длительный срок снижает ежемесячное давление, но может увеличить общую стоимость.",
        "wi_buffer_ok": "✓ Теперь выше целевого буфера!",
        "wi_before": "✗ Всё ещё до зарплаты — временной риск остаётся.",
        "wi_same": "⚠ В тот же день, что и зарплата — риск сохраняется.",
        "wi_after": "✓ Платёж после зарплаты — временной риск устранён.",
        "disclaimer": "⚠ Отказ от ответственности",
        "disclaimer_text": "Этот инструмент — исследовательский MVP для магистерской диссертации об ответственном заимствовании. Он НЕ является финансовой консультацией, не одобряет и не отклоняет кредиты, не представляет ни один банк и не хранит личные данные. Перед принятием решения о займе всегда изучайте официальные условия кредитора и обращайтесь к квалифицированному финансовому советнику.",
        "btn_restart": "🔄 Начать заново",
        "above_buffer": "✓ Остаток выше вашего целевого буфера {0}.",
        "below_buffer": "Вы будете на {0} ниже целевого буфера в {1}.",
    },

    "uz": {
        "app_title": "Sun'iy Intellekt Kredit Yetarliligi Assistenti",
        "app_sub": "Mas'ul qarz olish · Maosh hisobga olgan tahlil · Tadqiqot MVP",
        "intro_h": "Keyingi maoshinggacha kredit yetarli ekanligini tekshiring",
        "intro_p": "Bu tadqiqot MVP yangi kreditning daromadingiz, xarajatlaringiz, joriy qarzingiz va maosh sanangizga mosligi tushunishga yordam beradi. Ma'lumotlar saqlanmaydi.",
        "badge_data": "🔒 Shaxsiy ma'lumot yo'q",
        "badge_uzs": "🇺🇿 Faqat UZS",
        "badge_mvp": "🔬 Tadqiqot MVP",
        "badge_bank": "🏦 Bank qarori emas",
        "badge_score": "📊 Tushuntirilgan baholash",
        "btn_start": "Boshlash →",
        "lang_screen_title": "Tilni tanlang",
        "step_labels": ["Kirish", "Kredit", "Daromad", "Nazorat", "Xarajatlar", "Natija"],
        "step_credit": "💳 Kredit ma'lumotlari",
        "step_income": "💰 Daromad va maosh",
        "step_control": "🔍 Nazorat va shaffoflik",
        "step_expenses": "🧾 Xarajatlar",
        "step_result": "📊 Natija",
        "btn_next": "Keyingi →",
        "btn_back": "← Orqaga",
        "btn_calc": "🔍 Yetarlilikni tahlil qilish",
        "credit_title": "Kredit ma'lumotlari",
        "credit_desc": "Ko'rib chiqayotgan kreditingizni kiriting. Barcha qiymatlar UZS da.",
        "f_amount": "Kredit miqdori (UZS)",
        "f_term": "Muddat (oy)",
        "f_rate": "Yillik foiz / komissiya (%)",
        "f_rate_hint": "Noma'lum bo'lsa 0 qoldiring — to'lov teng taqsimlanadi.",
        "f_pay_date": "Birinchi to'lov sanasi",
        "f_know_monthly": "Oylik to'lovni allaqachon bilasizmi?",
        "f_know_monthly_yes": "Ha — men bilaman",
        "f_know_monthly_no": "Yo'q — men uchun hisoblang",
        "f_monthly_amt": "Oylik to'lovingiz (UZS)",
        "f_know_total": "Jami to'lov miqdorini bilasizmi?",
        "f_know_total_yes": "Ha — men bilaman",
        "f_know_total_no": "Yo'q — hisoblang",
        "f_total_amt": "Jami to'lov miqdori (UZS)",
        "f_purpose": "Bu kredit:",
        "f_purpose_ess": "Muhim / zarur ehtiyoj uchun",
        "f_purpose_non": "Shoshilmas / ixtiyoriy xarid uchun",
        "f_new_for_old": "Bu yangi kredit boshqa kreditni to'lash uchun kerakmi?",
        "income_title": "Daromad va maosh",
        "income_desc": "Faqat o'z pulingizdan foydalaning — kredit limitlari yoki qarz mablag'larni kiritmang.",
        "f_income": "Oylik daromad / maosh (UZS)",
        "f_salary_date": "Keyingi kutilayotgan maosh sanasi",
        "f_own_bal": "Joriy o'z balansingiz (UZS) — ixtiyoriy",
        "f_stability": "Maoshingiz odatda kutilgan sanada keladimi?",
        "f_stab_1": "Barqaror — doim o'z vaqtida",
        "f_stab_2": "Ba'zan 1–3 kun kechikadi",
        "f_stab_3": "Ko'pincha kechikadi",
        "f_stab_4": "Tartibsiz daromad",
        "f_existing_q": "Sizda boshqa oylik kredit to'lovlari bormi?",
        "f_existing_amt": "Mavjud oylik kredit to'lovlari jami (UZS)",
        "f_buffer": "Barcha to'lovlardan keyin saqlamoqchi bo'lgan minimal qoldiq (UZS) — ixtiyoriy",
        "control_title": "Nazorat va shaffoflik",
        "control_desc": "Bu savollar mas'ul qarz olish bo'yicha tadqiqotlarga asoslangan.",
        "f_penalty": "To'lovni o'tkazib yuborsangiz qanday jarima qo'llanilishini tushunasizmi?",
        "f_delay": "Maosh 3 kun kechiksa ham to'lovni amalga oshira olasizmi?",
        "f_separation": "O'z pulingiz va qarz mablag'lari aniq ajratilganmi?",
        "f_autopay": "To'lov hisobdan avtomatik hisobdan chiqarib olinadimi?",
        "yes": "Ha", "no": "Yo'q", "not_sure": "Ishonchim komil emas",
        "exp_title": "Keyingi maoshgacha bo'lgan xarajatlar",
        "exp_desc": "Majburiy xarajatlar doimo hisobga kiritiladi.",
        "f_housing": "Uy-joy / ijara (UZS)",
        "f_food": "Oziq-ovqat va kundalik ehtiyojlar (UZS)",
        "f_transport": "Transport (UZS)",
        "f_other_ess": "Boshqa zaruriy xarajatlar (UZS)",
        "f_one_off_q": "Keyingi maoshgacha yirik bir martalik xarajat kutasizmi?",
        "f_one_off_amt": "Bir martalik xarajat miqdori (UZS)",
        "flex_label": "Egiluvchan xarajatlar (ixtiyoriy)",
        "flex_desc": "Bu ma'lumotlarni qo'shish aniqroq tavsiyalar berishga yordam beradi.",
        "f_entertain": "Ko'ngilochar (UZS)",
        "f_shopping": "Xarid (UZS)",
        "f_subs": "Obunalar (UZS)",
        "f_sport": "Sport / hobbi (UZS)",
        "v_credit": "Iltimos, kredit miqdorini kiriting.",
        "v_term": "Iltimos, kredit muddatini tanlang.",
        "v_income": "Iltimos, oylik daromadingizni kiriting.",
        "v_paydate": "Iltimos, birinchi to'lov sanasini tanlang.",
        "v_saldate": "Iltimos, keyingi maosh sanasini tanlang.",
        "v_incomplete": "Natija olish uchun majburiy maydonlarni to'ldiring.",
        "res_title_low": "Boshqarib bo'ladigan ko'rinadi",
        "res_title_mod": "Ko'rib chiqish tavsiya etiladi",
        "res_title_high": "Kechiktirishni ko'rib chiqing",
        "res_title_crit": "Kritik bosim ogohlantirishi",
        "res_level_low": "Past bosim / Boshqarib bo'ladi",
        "res_level_mod": "O'rtacha bosim / Ko'rib chiqish tavsiya etiladi",
        "res_level_high": "Yuqori bosim / Kechiktirishni ko'rib chiqing",
        "res_level_crit": "Kritik bosim / Kuchli ogohlantirish",
        "res_text_low": "Kiritilgan ma'lumotlarga ko'ra bu kredit boshqarib bo'ladigan ko'rinadi.",
        "res_text_mod": "Kredit mumkin, lekin ba'zi omillar sezilarli bosim yaratadi.",
        "res_text_high": "Bu kreditni o'zgarishsiz boshqarish qiyin bo'lishi mumkin.",
        "res_text_crit": "Bu kredit kritik moliyaviy bosim yaratishi mumkin.",
        "score_label": "Bosim ko'rsatkichi",
        "summary_title": "Moliyaviy xulosa",
        "m_credit": "Kredit miqdori",
        "m_monthly": "Oylik to'lov (taxminiy)",
        "m_total": "Jami to'lov",
        "m_income": "Oylik daromad",
        "m_essential": "Zaruriy xarajatlar",
        "m_existing": "Mavjud oylik to'lovlar",
        "m_left": "To'lovlar va xarajatlardan keyin qoldiq",
        "m_flex": "Egiluvchan xarajatlar",
        "m_pti": "To'lov / daromad",
        "m_tdti": "Qarz / daromad",
        "timing_label": "To'lov vaqti",
        "timing_score": "Vaqtinchalik risk bali",
        "timing_before": "To'lov maoshdan OLDIN ❌",
        "timing_same": "To'lov maosh KUNI ⚠️",
        "timing_after": "To'lov maoshdan KEYIN ✅",
        "shortage_msg": "Xarajatlar va to'lovlaringiz mavjud pulingizdan oshib ketadi:",
        "ai_title": "Assistent tahlili",
        "ai_sub": "Shaffof baholash — faqat kiritilgan ma'lumotlarga asoslangan",
        "ai_drivers": "Asosiy risk omillari",
        "ai_no_drivers": "Kiritilgan ma'lumotlardan asosiy risk omillari aniqlanmadi.",
        "rec_title": "💡 Tavsiya",
        "rec_low": "Kiritilgan ma'lumotlarga ko'ra bu kredit boshqarib bo'ladigan ko'rinadi. Shunga qaramay, kreditni tasdiqlashdan oldin rasmiy shartlarni, jami to'lovni va to'lov sanasini tekshiring.",
        "rec_mod": "Kredit mumkin, lekin ba'zi omillar bosim yaratadi. Shartlarni ko'rib chiqing, miqdorni kamaytiring, to'lov sanasini maoshdan keyin o'tkazing yoki egiluvchan xarajatlarni qisqartiring.",
        "rec_high": "Bu kreditni o'zgarishsiz boshqarish qiyin. Kechiktirish, miqdorni kamaytirish yoki to'lov sanasini o'zgartirish yaxshiroq.",
        "rec_crit": "Bu kredit kritik moliyaviy bosim yaratishi mumkin. Hozir olish xavfli. Vaziyat shoshilinch bo'lsa professional moliyaviy maslahat oling.",
        "rec_timing": "To'lov sanasini maoshdan keyinga o'tkazing — bu vaqtinchalik bosimni to'g'ridan-to'g'ri kamaytiradi.",
        "rec_total": "Tasdiqlashdan oldin kreditordan rasmiy jami to'lov miqdorini so'rang.",
        "rec_flex": "Egiluvchan xarajatlarni {0} ga kamaytirish qoldig'ingizni yaxshilaydi.",
        "rec_tdti": "Barcha oylik qarz to'lovlarini birgalikda ko'rib chiqing, nafaqat yangi kreditni.",
        "rec_new_old": "Eski kreditni to'lash uchun yangi kredit olish qo'shimcha risk yaratadi. Restrukturizatsiyani ko'rib chiqing.",
        "rec_pti": "Yangi to'lovingiz daromadning {0}% ni tashkil etadi — kichikroq miqdor yoki uzunroq muddatni ko'rib chiqing.",
        "rec_actions": "Aniq harakatlar:",
        "breakdown_title": "🔢 Baho tarkibi",
        "wi_title": "🔧 «Nima bo'lsa» stsenariylar",
        "wi_tip": "Vaziyatga ta'sirini ko'rish uchun bir vaqtda bitta o'zgaruvchini o'zgartiring.",
        "wi_amt_title": "💰 Kichikroq kredit miqdori",
        "wi_amt_desc": "Agar kamroq qarz olsangiz?",
        "wi_term_title": "📅 Uzunroq muddat",
        "wi_term_desc": "Agar muddatni uzaytirsangiz?",
        "wi_flex_title": "✂ Egiluvchan xarajatlarni qisqartirish",
        "wi_flex_desc": "Agar ixtiyoriy xarajatlarni qisqartirsangiz?",
        "wi_income_title": "📈 Qo'shimcha daromad",
        "wi_income_desc": "Agar to'lovdan oldin qo'shimcha daromad olsangiz?",
        "wi_recalc": "Qayta hisoblash →",
        "wi_term_warn": "⚠ Uzunroq muddat oylik bosimni kamaytirishi mumkin, lekin umumiy xarajatni oshirishi mumkin.",
        "wi_buffer_ok": "✓ Endi maqsadli bufer ustida!",
        "wi_before": "✗ Hali ham maoshdan oldin — vaqtinchalik risk saqlanmoqda.",
        "wi_same": "⚠ Maosh kuni — ba'zi risk saqlanmoqda.",
        "wi_after": "✓ To'lov maoshdan keyin — vaqtinchalik risk bartaraf etildi.",
        "disclaimer": "⚠ Tadqiqot bo'yicha ogohlantirishlar",
        "disclaimer_text": "Bu vosita mas'ul qarz olish bo'yicha magistr dissertatsiyasi uchun tadqiqot MVP hisoblanadi. U moliyaviy maslahat BERMAYDI, kreditlarni tasdiqlamaydi yoki rad etmaydi, hech bir bankni ifodalamaydi va shaxsiy ma'lumotlarni saqlamaydi. Qarz olish bo'yicha qaror qabul qilishdan oldin doimo kreditorning rasmiy shartlarini ko'rib chiqing va malakali moliyaviy maslahatchi bilan maslahatlashing.",
        "btn_restart": "🔄 Qaytadan boshlash",
        "above_buffer": "✓ Qoldig'ingiz maqsadli bufer {0} dan yuqori.",
        "below_buffer": "Siz maqsadli bufer {1} dan {0} past bo'lasiz.",
    },
}

def T(key):
    lang = st.session_state.get("lang", "en")
    return LANG.get(lang, LANG["en"]).get(key, key)

# ═══════════════════════════════════════════════════════════════
# HELPER FUNCTIONS
# ═══════════════════════════════════════════════════════════════

def parse_money(value) -> float:
    if value is None: return 0.0
    try:
        return float(str(value).strip().replace(" ", "").replace(",", ""))
    except: return 0.0

def fmt(value: float) -> str:
    try:
        r = round(float(value))
        if r < 0:
            return f"-{abs(r):,} UZS".replace(",", " ")
        return f"{r:,} UZS".replace(",", " ")
    except: return "0 UZS"

def safe_divide(n: float, d: float) -> float:
    if d == 0 or math.isnan(d) or math.isinf(d): return 0.0
    r = n / d
    return 0.0 if (math.isnan(r) or math.isinf(r)) else r

def calculate_monthly_payment(credit_amount, annual_rate, term_months) -> float:
    if term_months <= 0 or credit_amount <= 0: return 0.0
    if annual_rate <= 0: return round(credit_amount / term_months)
    mr = annual_rate / 100 / 12
    try:
        f = (1 + mr) ** term_months
        return round(credit_amount * (mr * f) / (f - 1))
    except: return round(credit_amount / term_months)

def calculate_total_repayment(mp, term) -> float:
    return round(mp * term)

def validate_required_inputs(data) -> list:
    errors = []
    if data.get("credit_amount", 0) <= 0: errors.append(T("v_credit"))
    if data.get("term_months", 0) <= 0:   errors.append(T("v_term"))
    if data.get("monthly_income", 0) <= 0: errors.append(T("v_income"))
    if data.get("first_payment_date") is None: errors.append(T("v_paydate"))
    if data.get("next_salary_date") is None:   errors.append(T("v_saldate"))
    return errors

def assess_timing(fpd, nsd, stability, delay_handle) -> dict:
    if fpd is None or nsd is None:
        return {"category": "unknown", "score": 0, "label": "?", "stability_bonus": 0, "delay_bonus": 0}
    if fpd < nsd:   cat, base, lbl = "before", 20, T("timing_before")
    elif fpd == nsd: cat, base, lbl = "same",   8,  T("timing_same")
    else:           cat, base, lbl = "after",   0,  T("timing_after")
    sb = {"stable": 0, "sometimes": 7, "often": 14, "irregular": 16}.get(stability, 0)
    db = {"yes": 0, "not_sure": 6, "no": 12}.get(delay_handle, 0)
    return {"category": cat, "score": base + sb + db, "label": lbl, "stability_bonus": sb, "delay_bonus": db}

def calculate_pressure_score(data) -> dict:
    mp  = data["monthly_payment"]
    inc = data["monthly_income"]
    exp = data["essential_expenses"]
    ex  = data["existing_payments"]
    own = data["own_balance"]
    buf = data["comfort_buffer"]
    fpd = data["first_payment_date"]
    nsd = data["next_salary_date"]

    pti  = safe_divide(mp, inc)
    total_debt = ex + mp
    tdti = safe_divide(total_debt, inc)

    money_left = inc + own - ex - mp - exp

    # A
    if pti<=.10: ps=3
    elif pti<=.20: ps=8
    elif pti<=.30: ps=15
    elif pti<=.40: ps=25
    elif pti<=.50: ps=35
    else: ps=45
    # B
    if tdti<=.20: ts=2
    elif tdti<=.35: ts=8
    elif tdti<=.45: ts=16
    elif tdti<=.60: ts=25
    else: ts=35
    # C
    if money_left>=buf: ls=0
    elif money_left>0: ls=15
    elif money_left==0: ls=22
    else: ls=35

    timing = assess_timing(fpd, nsd, data["salary_stability"], data["can_delay_handle"])
    tims = timing["score"]
    exs  = 8 if data["has_existing_loans"] else 0
    nfos = {"no":0,"not_sure":8,"yes":20}.get(data["new_for_old"],0)
    uts  = 0 if data["know_total_repayment"] else 8
    pens = {"yes":0,"not_sure":4,"no":8}.get(data["penalty_knowledge"],0)
    seps = {"yes":0,"not_sure":4,"no":6}.get(data["fund_separation"],0)
    aps  = 7 if (data["is_auto_pay"] and timing["category"] in ("before","same")) else 0
    nurs = 7 if data["credit_purpose"]=="non_urgent" else 0
    oos  = 8 if data["has_one_off_expense"] else 0

    raw = ps+ts+ls+tims+exs+nfos+uts+pens+seps+aps+nurs+oos
    score = min(100, max(0, round(raw)))

    if score<=24:   level, ll = "low",  T("res_level_low")
    elif score<=49: level, ll = "mod",  T("res_level_mod")
    elif score<=74: level, ll = "high", T("res_level_high")
    else:           level, ll = "crit", T("res_level_crit")

    return {
        "score": score, "level": level, "level_label": ll,
        "pti": pti, "tdti": tdti, "money_left": money_left,
        "total_monthly_debt": total_debt,
        "comfort_gap": max(0, buf - money_left),
        "possible_shortage": max(0, -money_left),
        "timing": timing,
        "pti_score": ps, "tdti_score": ts, "left_score": ls,
        "timing_score": tims, "existing_score": exs,
        "new_for_old_score": nfos, "unknown_total_score": uts,
        "penalty_score": pens, "separation_score": seps,
        "auto_pay_score": aps, "non_urgent_score": nurs, "one_off_score": oos,
    }

def build_recommendation(result, data) -> str:
    level = result["level"]
    base = T(f"rec_{level}")
    extras = []
    if result["timing"]["category"] == "before":
        extras.append(T("rec_timing"))
    if not data.get("know_total_repayment", True):
        extras.append(T("rec_total"))
    flex = data.get("flexible_expenses", 0)
    ml   = result["money_left"]
    buf  = data.get("comfort_buffer", 0)
    if flex > 0 and ml < buf:
        extras.append(T("rec_flex").format(fmt(flex)))
    if result["tdti"] > 0.45:
        extras.append(T("rec_tdti"))
    if data.get("new_for_old") == "yes":
        extras.append(T("rec_new_old"))
    if result["pti"] > 0.4:
        extras.append(T("rec_pti").format(round(result["pti"]*100)))
    if extras:
        return base + "\n\n**" + T("rec_actions") + "**\n" + "\n".join(f"• {e}" for e in extras)
    return base

def build_risk_drivers(result, data) -> list:
    drivers = []
    if result["pti_score"] >= 15:
        drivers.append(("⚠", f"{T('m_pti')}: {round(result['pti']*100)}%"))
    if result["tdti_score"] >= 16:
        drivers.append(("⚠", f"{T('m_tdti')}: {round(result['tdti']*100)}%"))
    if result["left_score"] >= 22:
        drivers.append(("⚠", f"{T('m_left')}: {fmt(result['money_left'])}"))
    if result["timing"]["category"] == "before":
        drivers.append(("📅", result["timing"]["label"]))
    if result["timing"]["stability_bonus"] >= 7:
        drivers.append(("📅", T("f_stab_2") if result["timing"]["stability_bonus"]==7 else T("f_stab_3")))
    if result["new_for_old_score"] >= 8:
        drivers.append(("🔄", T("f_new_for_old")))
    if result["unknown_total_score"] > 0:
        drivers.append(("?", T("rec_total")))
    if result["existing_score"] > 0:
        drivers.append(("💳", T("f_existing_q")))
    if result["non_urgent_score"] > 0:
        drivers.append(("🛍", T("f_purpose_non")))
    if result["one_off_score"] > 0:
        drivers.append(("💸", T("f_one_off_q")))
    return drivers[:6]

# ═══════════════════════════════════════════════════════════════
# CSS
# ═══════════════════════════════════════════════════════════════
def inject_css():
    st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700;800;900&family=Manrope:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');
:root{--bg:#ecf0f8;--surface:#fff;--border:#dde5f4;--border2:#c8d6ee;
  --primary:#2563eb;--primary-d:#1d4ed8;--primary-l:#eef4ff;
  --low:#0d9488;--low-bg:#f0fdfa;--low-bd:#6ee7b7;
  --mod:#b45309;--mod-bg:#fffbeb;--mod-bd:#fcd34d;
  --high:#c2410c;--high-bg:#fff7ed;--high-bd:#fdba74;
  --crit:#b91c1c;--crit-bg:#fef2f2;--crit-bd:#fca5a5;
  --text:#0c1829;--muted:#536175;
  --sh:0 4px 24px rgba(12,24,41,.07);
  --ff:'Manrope',system-ui,sans-serif;--fh:'Outfit',system-ui,sans-serif;--mono:'JetBrains Mono',monospace}
[data-testid="stAppViewContainer"]{background:radial-gradient(ellipse 90% 55% at 50% -5%,#d4e3ff 0%,#ecf0f8 65%);font-family:var(--ff)}
[data-testid="stHeader"]{background:transparent}
[data-testid="block-container"]{max-width:860px;padding:0 16px 80px}
#MainMenu,footer,.stDeployButton{display:none!important}
.app-header{background:rgba(255,255,255,.92);backdrop-filter:blur(14px);border:1px solid var(--border);border-radius:20px;padding:16px 22px;display:flex;align-items:center;gap:14px;margin-bottom:20px;box-shadow:var(--sh)}
.app-logo{background:linear-gradient(135deg,#60a5fa,#1d4ed8);color:#fff;width:44px;height:44px;border-radius:14px;display:flex;align-items:center;justify-content:center;font-family:var(--fh);font-size:14px;font-weight:900;box-shadow:0 4px 12px rgba(37,99,235,.35);flex-shrink:0}
.app-header h1{font-family:var(--fh);font-size:18px;font-weight:800;color:var(--text);letter-spacing:-.03em;margin:0}
.app-header p{font-size:12px;color:var(--muted);margin:2px 0 0}
/* Progress bar */
.progress-wrap{background:#fff;border:1px solid var(--border);border-radius:16px;padding:12px 16px;margin-bottom:18px;box-shadow:var(--sh)}
.progress-steps{display:flex;gap:4px;margin-bottom:8px}
.prog-step{flex:1;height:6px;border-radius:999px;background:#dce8f8;transition:background .3s}
.prog-step.done{background:var(--primary)}
.prog-step.active{background:var(--primary);opacity:.6}
.progress-label{font-size:12px;color:var(--muted);font-weight:700;text-align:center}
/* Cards */
.card{background:#fff;border:1px solid var(--border);border-radius:20px;padding:24px;box-shadow:var(--sh);margin-bottom:16px}
.card-title{font-family:var(--fh);font-size:20px;font-weight:800;color:var(--text);letter-spacing:-.04em;margin-bottom:6px}
.card-desc{font-size:14px;color:var(--muted);margin-bottom:14px}
/* Intro */
.intro-card{background:linear-gradient(155deg,#fff 0%,#eef4ff 100%);border:1px solid var(--border);border-radius:24px;padding:28px 24px;margin-bottom:20px;box-shadow:var(--sh)}
.intro-card h2{font-family:var(--fh);font-size:clamp(22px,5vw,34px);font-weight:800;letter-spacing:-.05em;line-height:1.1;color:var(--text);margin-bottom:10px}
.intro-card p{font-size:15px;color:#3a5070;margin-bottom:14px}
.badges{display:flex;flex-wrap:wrap;gap:7px;margin:12px 0 4px}
.badge{background:#fff;border:1px solid var(--border);border-radius:999px;padding:5px 11px;color:#4a5e78;font-size:12px;font-weight:700}
/* Section label */
.section-label{font-family:var(--fh);font-size:13px;font-weight:800;text-transform:uppercase;letter-spacing:.07em;color:var(--primary);display:flex;align-items:center;gap:7px;margin-bottom:12px}
.section-label::before{content:'';display:block;width:3px;height:14px;background:var(--primary);border-radius:2px}
/* Tip */
.tip{background:#f4f8ff;border:1px solid #d2e1ff;border-radius:12px;padding:11px 13px;color:#3a5070;font-size:13px;margin-bottom:14px}
/* Validation error */
.val-error{background:var(--crit-bg);border:1px solid var(--crit-bd);color:#7f1d1d;border-radius:14px;padding:13px 14px;font-size:14px;margin-bottom:14px}
/* Metrics */
.metric-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:10px;margin-bottom:14px}
@media(max-width:500px){.metric-grid{grid-template-columns:1fr}}
.metric{background:#f4f8ff;border:1px solid var(--border);border-radius:14px;padding:13px 14px}
.metric-l{font-size:12px;color:var(--muted);font-weight:600;margin-bottom:4px}
.metric-v{font-size:15px;font-weight:800;font-family:var(--mono);color:var(--text);word-break:break-word;overflow-wrap:anywhere}
.metric-v.neg{color:var(--crit)}
.metric-v.pos{color:var(--low)}
/* Result hero */
.result-hero{border-radius:24px;padding:24px;border:2px solid var(--border);background:#fff;box-shadow:var(--sh);margin-bottom:16px}
.result-hero.low{border-color:var(--low-bd);background:linear-gradient(170deg,#fff,var(--low-bg))}
.result-hero.mod{border-color:var(--mod-bd);background:linear-gradient(170deg,#fff,var(--mod-bg))}
.result-hero.high{border-color:var(--high-bd);background:linear-gradient(170deg,#fff,var(--high-bg))}
.result-hero.crit{border-color:var(--crit-bd);background:linear-gradient(170deg,#fff,var(--crit-bg))}
.result-chip{display:inline-flex;border-radius:999px;padding:5px 13px;font-size:11px;font-weight:800;margin-bottom:12px;letter-spacing:.05em;text-transform:uppercase}
.result-chip.low{background:var(--low-bg);color:var(--low)}
.result-chip.mod{background:var(--mod-bg);color:var(--mod)}
.result-chip.high{background:var(--high-bg);color:var(--high)}
.result-chip.crit{background:var(--crit-bg);color:var(--crit)}
.result-title{font-family:var(--fh);font-size:26px;line-height:1.1;letter-spacing:-.05em;font-weight:800;color:var(--text);margin-bottom:8px}
.result-text{color:#3a5070;font-size:14px;line-height:1.65}
.score-wrap{margin-top:18px;background:#f4f8ff;border:1px solid var(--border);border-radius:14px;padding:14px}
.score-row{display:flex;justify-content:space-between;margin-bottom:4px}
.score-label{font-size:12px;font-weight:700;color:var(--muted)}
.score-val{font-size:20px;font-weight:800;font-family:var(--mono);color:var(--text)}
.score-bar{height:10px;background:#dce8f8;border-radius:999px;overflow:hidden}
.score-fill{height:100%;border-radius:999px}
.score-fill.low{background:var(--low)}
.score-fill.mod{background:var(--mod)}
.score-fill.high{background:var(--high)}
.score-fill.crit{background:var(--crit)}
/* AI box */
.ai-box{background:linear-gradient(155deg,#f0f5ff,#f8f9ff);border:1.5px solid #c5d5f8;border-radius:22px;padding:22px;margin-bottom:16px}
.ai-box-header{display:flex;align-items:center;gap:13px;margin-bottom:18px}
.ai-icon{width:44px;height:44px;border-radius:14px;flex-shrink:0;background:linear-gradient(135deg,#3b82f6,#1d4ed8);display:flex;align-items:center;justify-content:center;font-family:var(--fh);font-size:13px;font-weight:900;color:#fff;box-shadow:0 4px 12px rgba(29,78,216,.3)}
.ai-box-title{font-family:var(--fh);font-size:16px;font-weight:800;color:var(--text)}
.ai-box-sub{font-size:12px;color:var(--muted);margin-top:2px}
.ai-section{margin-bottom:14px;padding-bottom:14px;border-bottom:1px solid rgba(197,213,248,.4)}
.ai-section:last-child{margin-bottom:0;padding-bottom:0;border-bottom:none}
.ai-section-label{font-size:11px;font-weight:800;text-transform:uppercase;letter-spacing:.09em;color:var(--primary);margin-bottom:8px;display:flex;align-items:center;gap:6px}
.ai-section-label::before{content:'';display:block;width:3px;height:12px;background:var(--primary);border-radius:2px;flex-shrink:0}
.ai-item{display:flex;gap:8px;font-size:14px;color:#2a4060;margin-bottom:8px;align-items:flex-start}
.ai-item:last-child{margin-bottom:0}
.ai-icon-sm{width:22px;height:22px;border-radius:7px;flex-shrink:0;margin-top:1px;display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:900}
.ai-warn{background:#fff3cd;color:var(--mod)}
/* What-if */
.wi-box{background:#f4f8ff;border:1px solid var(--border);border-radius:16px;padding:16px;margin-bottom:12px}
.wi-title{font-family:var(--fh);font-size:13px;font-weight:800;color:var(--text);margin-bottom:4px}
.wi-desc{font-size:12px;color:var(--muted);margin-bottom:10px;line-height:1.5}
.wi-result{margin-top:10px;background:#fff;padding:10px 12px;border-radius:10px;border:1px solid var(--border);font-size:13px;line-height:1.6}
.wi-pos{color:var(--low);font-weight:800}
.wi-neg{color:var(--crit);font-weight:800}
/* Disclaimer */
.disclaimer{font-size:12px;color:var(--muted);background:#f4f8ff;border:1px dashed var(--border2);border-radius:14px;padding:14px;line-height:1.65}
.disclaimer strong{color:#1e3356;display:block;margin-bottom:5px;font-size:13px}
/* Lang screen */
.lang-screen{min-height:100vh;background:linear-gradient(155deg,#07111f 0%,#1a3460 50%,#07111f 100%);display:flex;align-items:center;justify-content:center;padding:24px;position:fixed;inset:0;z-index:999}
.lang-box{max-width:400px;width:100%;color:#fff;text-align:center}
.lang-logo{width:70px;height:70px;border-radius:22px;margin:0 auto 20px;background:linear-gradient(135deg,#60a5fa,#1d4ed8);display:flex;align-items:center;justify-content:center;font-family:var(--fh);font-size:18px;font-weight:900;box-shadow:0 8px 32px rgba(37,99,235,.45)}
/* Buttons override */
[data-testid="stButton"]>button{background:var(--primary)!important;color:#fff!important;border:none!important;border-radius:14px!important;font-weight:800!important;font-family:var(--fh)!important;padding:10px 20px!important;font-size:14px!important;box-shadow:0 6px 18px rgba(37,99,235,.22)!important}
[data-testid="stButton"]>button:hover{background:var(--primary-d)!important}
label[data-testid="stWidgetLabel"]{font-size:13px!important;font-weight:700!important;color:#1e3356!important}
[data-testid="stExpander"]{border:1px solid var(--border)!important;border-radius:16px!important;background:#fafcff!important}
/* Text inputs — clean look, no number spinners */
[data-testid="stTextInput"] input {
  border: 1.5px solid var(--border2) !important;
  border-radius: 12px !important;
  background: #fafcff !important;
  font-family: var(--mono) !important;
  font-size: 15px !important;
  font-weight: 600 !important;
  color: var(--text) !important;
  padding: 10px 14px !important;
  transition: border-color .15s, box-shadow .15s !important;
}
[data-testid="stTextInput"] input:focus {
  border-color: var(--primary) !important;
  box-shadow: 0 0 0 3px rgba(37,99,235,.10) !important;
  background: #fff !important;
}
[data-testid="stTextInput"] input::placeholder {
  color: #afc3db !important;
  font-weight: 400 !important;
}
/* Date input */
[data-testid="stDateInput"] input {
  border: 1.5px solid var(--border2) !important;
  border-radius: 12px !important;
  background: #fafcff !important;
  font-size: 14px !important;
  padding: 10px 14px !important;
}
/* Caption styling */
[data-testid="stCaptionContainer"] {
  color: var(--primary-d) !important;
  font-family: var(--mono) !important;
  font-size: 12px !important;
  font-weight: 600 !important;
  margin-top: -6px !important;
}
/* Radio pills */
[data-testid="stRadio"] > div {
  gap: 8px !important;
}
[data-testid="stRadio"] label {
  border: 1.5px solid var(--border2) !important;
  border-radius: 999px !important;
  padding: 7px 14px !important;
  background: #fafcff !important;
  font-size: 13px !important;
  font-weight: 700 !important;
  color: #3a5070 !important;
  cursor: pointer !important;
  transition: .15s !important;
}
[data-testid="stRadio"] label:has(input:checked) {
  border-color: var(--primary) !important;
  background: var(--primary-l) !important;
  color: var(--primary-d) !important;
}
/* Section divider */
.step-card {
  background: #fff;
  border: 1px solid var(--border);
  border-radius: 20px;
  padding: 22px 22px 8px;
  box-shadow: var(--sh);
  margin-bottom: 16px;
}
.step-card-title {
  font-family: var(--fh); font-size: 19px; font-weight: 800;
  color: var(--text); letter-spacing: -.04em; margin-bottom: 4px;
}
.step-card-desc {
  font-size: 13px; color: var(--muted); margin-bottom: 18px;
}
</style>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════
# SESSION STATE INIT
# ═══════════════════════════════════════════════════════════════
def init_state():
    defaults = {
        "lang": None,         # None = show lang picker
        "step": 0,            # 0=intro, 1=credit, 2=income, 3=control, 4=expenses, 5=result
        "result": None,
        "data": None,
        # form values persisted across steps
        "credit_amount": 0,
        "term_months": 6,
        "annual_rate": 0.0,
        "first_payment_date": None,
        "know_monthly": False,
        "monthly_payment_input": 0,
        "know_total": False,
        "total_repayment_input": 0,
        "credit_purpose": "essential",
        "new_for_old": "no",
        "monthly_income": 0,
        "next_salary_date": None,
        "own_balance": 0,
        "salary_stability": "stable",
        "has_existing_loans": False,
        "existing_payments": 0,
        "comfort_buffer": 0,
        "penalty_knowledge": "yes",
        "can_delay_handle": "yes",
        "fund_separation": "yes",
        "is_auto_pay": False,
        "housing": 0, "food": 0, "transport": 0, "other_essential": 0,
        "has_one_off": False, "one_off_amount": 0,
        "entertainment": 0, "shopping": 0, "subscriptions": 0, "sport_hobbies": 0,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

# ═══════════════════════════════════════════════════════════════
# UI COMPONENTS
# ═══════════════════════════════════════════════════════════════

def render_header():
    st.markdown(f"""
    <div class="app-header">
      <div class="app-logo">AI</div>
      <div>
        <h1>{T('app_title')}</h1>
        <p>{T('app_sub')}</p>
      </div>
    </div>
    """, unsafe_allow_html=True)

def render_progress(step):
    labels = T("step_labels")  # list
    total = 5  # steps 1-5 (0=intro not counted)
    html = '<div class="progress-wrap"><div class="progress-steps">'
    for i in range(1, total + 1):
        cls = "done" if i < step else ("active" if i == step else "")
        html += f'<div class="prog-step {cls}"></div>'
    html += "</div>"
    if 1 <= step <= 5:
        html += f'<div class="progress-label">{labels[step]} — {step} / {total}</div>'
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)

def section_label(text):
    st.markdown(f'<div class="section-label">{text}</div>', unsafe_allow_html=True)

def tip(text):
    st.markdown(f'<div class="tip">{text}</div>', unsafe_allow_html=True)

def val_error(text):
    st.markdown(f'<div class="val-error">⚠ {text}</div>', unsafe_allow_html=True)

def metric_grid(*items):
    html = '<div class="metric-grid">'
    for label, value, cls in items:
        html += f'<div class="metric"><div class="metric-l">{label}</div><div class="metric-v {cls}">{value}</div></div>'
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════
# STEP PAGES
# ═══════════════════════════════════════════════════════════════

def page_lang():
    st.markdown("""
    <style>
    [data-testid="block-container"]{padding-top:0!important}
    </style>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div style="min-height:90vh;display:flex;align-items:center;justify-content:center;
         background:linear-gradient(155deg,#07111f 0%,#1a3460 50%,#07111f 100%);
         border-radius:24px;padding:40px 24px;margin-top:10px">
      <div style="max-width:380px;width:100%;text-align:center;color:#fff">
        <div style="width:70px;height:70px;border-radius:22px;margin:0 auto 20px;
             background:linear-gradient(135deg,#60a5fa,#1d4ed8);display:flex;
             align-items:center;justify-content:center;font-family:'Outfit',sans-serif;
             font-size:18px;font-weight:900;box-shadow:0 8px 32px rgba(37,99,235,.45)">AI</div>
        <h1 style="font-family:'Outfit',sans-serif;font-size:22px;font-weight:800;
             letter-spacing:-.03em;line-height:1.15;margin-bottom:6px">
             AI Credit Affordability Assistant</h1>
        <p style="color:#94a3b8;font-size:13px;margin-bottom:28px">
             Responsible borrowing · Salary-aware analysis · Research MVP</p>
        <p style="font-size:11px;font-weight:700;color:#475569;text-transform:uppercase;
             letter-spacing:.1em;margin-bottom:14px">Choose language / Выберите язык / Tilni tanlang</p>
      </div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("🇬🇧 English", use_container_width=True):
            st.session_state.lang = "en"
            st.session_state.step = 0
            st.rerun()
    with col2:
        if st.button("🇷🇺 Русский", use_container_width=True):
            st.session_state.lang = "ru"
            st.session_state.step = 0
            st.rerun()
    with col3:
        if st.button("🇺🇿 O'zbek", use_container_width=True):
            st.session_state.lang = "uz"
            st.session_state.step = 0
            st.rerun()

    st.markdown("""
    <p style="text-align:center;color:#334155;font-size:11px;margin-top:12px">
    ⚠ Research MVP · Not financial advice · Not a bank decision · No personal data collected</p>
    """, unsafe_allow_html=True)


def page_intro():
    render_header()
    st.markdown(f"""
    <div class="intro-card">
      <h2>{T('intro_h')}</h2>
      <p>{T('intro_p')}</p>
      <div class="badges">
        <span class="badge">{T('badge_data')}</span>
        <span class="badge">{T('badge_uzs')}</span>
        <span class="badge">{T('badge_mvp')}</span>
        <span class="badge">{T('badge_bank')}</span>
        <span class="badge">{T('badge_score')}</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="disclaimer">
      <strong>{T('disclaimer')}</strong>
      {T('disclaimer_text')}
    </div>
    """, unsafe_allow_html=True)
    st.write("")

    col_lang, col_start = st.columns([1, 2])
    with col_lang:
        if st.button("🌐 " + T("lang_screen_title"), use_container_width=True):
            st.session_state.lang = None
            st.rerun()
    with col_start:
        if st.button(T("btn_start"), use_container_width=True):
            st.session_state.step = 1
            st.rerun()


def page_credit():
    render_header()
    render_progress(1)

    st.markdown(f"""
    <div class="step-card">
      <div class="step-card-title">{T("credit_title")}</div>
      <div class="step-card-desc">{T("credit_desc")}</div>
    </div>
    """, unsafe_allow_html=True)

    # ── Row 1: Amount + Term
    col1, col2 = st.columns(2)
    with col1:
        amt_str = st.session_state.get("_saved_c_amt", "")
        amt_raw = st.text_input(T("f_amount"), value=amt_str, placeholder="5 000 000", key="_c_amt_txt")
        amt = parse_money(amt_raw)
        if amt > 0: st.caption(f"📌 {fmt(amt)}")
    with col2:
        term_str = st.session_state.get("_saved_c_term", "")
        term_raw = st.text_input(T("f_term"), value=term_str, placeholder="12", key="_c_term_txt")
        term = int(parse_money(term_raw)) if parse_money(term_raw) > 0 else 0

    # ── Row 2: Rate + Payment date
    col3, col4 = st.columns(2)
    with col3:
        rate_str = st.session_state.get("_saved_c_rate", "")
        rate_raw = st.text_input(T("f_rate"), value=rate_str, placeholder="0", key="_c_rate_txt", help=T("f_rate_hint"))
        rate = parse_money(rate_raw)
    with col4:
        fpd_val = st.session_state.first_payment_date
        fpd = st.date_input(T("f_pay_date"), value=fpd_val, key="_c_fpd",
                            min_value=date.today(), max_value=date.today() + timedelta(days=365))

    st.write("")
    # ── Monthly payment known?
    know_m = st.radio(
        T("f_know_monthly"),
        [T("f_know_monthly_no"), T("f_know_monthly_yes")],
        index=1 if st.session_state.know_monthly else 0,
        key="_c_knowm", horizontal=True,
    )
    mp_input = 0.0
    if know_m == T("f_know_monthly_yes"):
        mp_str = st.session_state.get("_saved_c_mp", "")
        mp_raw = st.text_input(T("f_monthly_amt"), value=mp_str, placeholder="500 000", key="_c_mp_txt")
        mp_input = parse_money(mp_raw)
        if mp_input > 0: st.caption(f"📌 {fmt(mp_input)}")

    # ── Total repayment known?
    know_t = st.radio(
        T("f_know_total"),
        [T("f_know_total_no"), T("f_know_total_yes")],
        index=1 if st.session_state.know_total else 0,
        key="_c_knowt", horizontal=True,
    )
    tr_input = 0.0
    if know_t == T("f_know_total_yes"):
        tr_str = st.session_state.get("_saved_c_tr", "")
        tr_raw = st.text_input(T("f_total_amt"), value=tr_str, placeholder="6 000 000", key="_c_tr_txt")
        tr_input = parse_money(tr_raw)
        if tr_input > 0: st.caption(f"📌 {fmt(tr_input)}")

    # ── Purpose + new-for-old
    purpose = st.radio(
        T("f_purpose"),
        [T("f_purpose_ess"), T("f_purpose_non")],
        index=0 if st.session_state.credit_purpose == "essential" else 1,
        key="_c_purpose",
    )
    nfo_opts = [T("no"), T("not_sure"), T("yes")]
    nfo_map  = {"no": 0, "not_sure": 1, "yes": 2}
    nfo = st.radio(
        T("f_new_for_old"), nfo_opts,
        index=nfo_map.get(st.session_state.new_for_old, 0),
        key="_c_nfo", horizontal=True,
    )

    st.write("")
    col_b, col_n = st.columns(2)
    with col_b:
        if st.button(T("btn_back"), use_container_width=True, key="back_c"):
            st.session_state.step = 0
            st.rerun()
    with col_n:
        if st.button(T("btn_next"), use_container_width=True, key="next_c"):
            errors = []
            if amt <= 0:  errors.append(T("v_credit"))
            if term <= 0: errors.append(T("v_term"))
            if fpd is None: errors.append(T("v_paydate"))
            if errors:
                for e in errors: val_error(e)
            else:
                st.session_state.credit_amount = int(amt)
                st.session_state.term_months   = int(term)
                st.session_state.annual_rate   = float(rate)
                st.session_state.first_payment_date = fpd
                st.session_state.know_monthly  = (know_m == T("f_know_monthly_yes"))
                st.session_state.monthly_payment_input = int(mp_input)
                st.session_state.know_total    = (know_t == T("f_know_total_yes"))
                st.session_state.total_repayment_input = int(tr_input)
                st.session_state.credit_purpose = "non_urgent" if purpose == T("f_purpose_non") else "essential"
                nfo_rev = {T("no"): "no", T("not_sure"): "not_sure", T("yes"): "yes"}
                st.session_state.new_for_old = nfo_rev.get(nfo, "no")
                st.session_state._saved_c_amt  = amt_raw
                st.session_state._saved_c_term = term_raw
                st.session_state._saved_c_rate = rate_raw
                st.session_state._saved_c_mp   = mp_raw if know_m == T("f_know_monthly_yes") else ""
                st.session_state._saved_c_tr   = tr_raw if know_t == T("f_know_total_yes") else ""
                st.session_state.step = 2
                st.rerun()


def page_income():
    render_header()
    render_progress(2)

    st.markdown(f"""
    <div class="step-card">
      <div class="step-card-title">{T("income_title")}</div>
      <div class="step-card-desc">{T("income_desc")}</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        inc_str = st.session_state.get("_saved_i_inc", "")
        inc_raw = st.text_input(T("f_income"), value=inc_str, placeholder="8 000 000", key="_i_inc_txt")
        inc = parse_money(inc_raw)
        if inc > 0: st.caption(f"📌 {fmt(inc)}")
    with col2:
        nsd_val = st.session_state.next_salary_date
        nsd = st.date_input(T("f_salary_date"), value=nsd_val, key="_i_nsd",
                            min_value=date.today(), max_value=date.today()+timedelta(days=90))

    own_str = st.session_state.get("_saved_i_own", "")
    own_raw = st.text_input(T("f_own_bal"), value=own_str, placeholder="0", key="_i_own_txt")
    own = parse_money(own_raw)
    if own > 0: st.caption(f"📌 {fmt(own)}")

    stab_opts = [T("f_stab_1"), T("f_stab_2"), T("f_stab_3"), T("f_stab_4")]
    stab_map  = {"stable": 0, "sometimes": 1, "often": 2, "irregular": 3}
    stab_rev  = {T("f_stab_1"): "stable", T("f_stab_2"): "sometimes",
                 T("f_stab_3"): "often",  T("f_stab_4"): "irregular"}
    stab = st.radio(T("f_stability"), stab_opts,
                    index=stab_map.get(st.session_state.salary_stability, 0), key="_i_stab")

    has_ex = st.radio(T("f_existing_q"), [T("no"), T("yes")],
                      index=1 if st.session_state.has_existing_loans else 0,
                      key="_i_hex", horizontal=True)
    ex_pay = 0.0
    if has_ex == T("yes"):
        ex_str = st.session_state.get("_saved_i_ex", "")
        ex_raw = st.text_input(T("f_existing_amt"), value=ex_str, placeholder="500 000", key="_i_ex_txt")
        ex_pay = parse_money(ex_raw)
        if ex_pay > 0: st.caption(f"📌 {fmt(ex_pay)}")

    buf_str = st.session_state.get("_saved_i_buf", "")
    buf_raw = st.text_input(T("f_buffer"), value=buf_str, placeholder="0", key="_i_buf_txt")
    buf = parse_money(buf_raw)
    if buf > 0: st.caption(f"📌 {fmt(buf)}")

    st.write("")
    col_b, col_n = st.columns(2)
    with col_b:
        if st.button(T("btn_back"), use_container_width=True, key="back_i"):
            st.session_state.step = 1
            st.rerun()
    with col_n:
        if st.button(T("btn_next"), use_container_width=True, key="next_i"):
            errors = []
            if inc <= 0: errors.append(T("v_income"))
            if nsd is None: errors.append(T("v_saldate"))
            if errors:
                for e in errors: val_error(e)
            else:
                st.session_state.monthly_income = int(inc)
                st.session_state.next_salary_date = nsd
                st.session_state.own_balance = int(own)
                st.session_state.salary_stability = stab_rev.get(stab, "stable")
                st.session_state.has_existing_loans = (has_ex == T("yes"))
                st.session_state.existing_payments = int(ex_pay)
                st.session_state.comfort_buffer = int(buf)
                st.session_state._saved_i_inc = inc_raw
                st.session_state._saved_i_own = own_raw
                st.session_state._saved_i_ex  = ex_raw if has_ex == T("yes") else ""
                st.session_state._saved_i_buf = buf_raw
                st.session_state.step = 3
                st.rerun()


def page_control():
    render_header()
    render_progress(3)

    st.markdown(f"""
    <div class="step-card">
      <div class="step-card-title">{T("control_title")}</div>
      <div class="step-card-desc">{T("control_desc")}</div>
    </div>
    """, unsafe_allow_html=True)

    yn_opts   = [T("yes"), T("not_sure"), T("no")]
    yn_map    = {"yes": 0, "not_sure": 1, "no": 2}
    yn_rev    = {T("yes"): "yes", T("not_sure"): "not_sure", T("no"): "no"}
    yn2_opts  = [T("yes"), T("no")]
    yn2_rev   = {T("yes"): True, T("no"): False}

    pen = st.radio(T("f_penalty"), yn_opts,
                   index=yn_map.get(st.session_state.penalty_knowledge, 0), key="_ct_pen")
    delay = st.radio(T("f_delay"), yn_opts,
                     index=yn_map.get(st.session_state.can_delay_handle, 0), key="_ct_del")
    sep = st.radio(T("f_separation"), yn_opts,
                   index=yn_map.get(st.session_state.fund_separation, 0), key="_ct_sep")
    auto = st.radio(T("f_autopay"), yn2_opts,
                    index=0 if not st.session_state.is_auto_pay else 1,
                    key="_ct_auto", horizontal=True)

    st.write("")
    col_b, col_n = st.columns(2)
    with col_b:
        if st.button(T("btn_back"), use_container_width=True, key="back_ct"):
            st.session_state.step = 2
            st.rerun()
    with col_n:
        if st.button(T("btn_next"), use_container_width=True, key="next_ct"):
            st.session_state.penalty_knowledge = yn_rev.get(pen, "yes")
            st.session_state.can_delay_handle  = yn_rev.get(delay, "yes")
            st.session_state.fund_separation   = yn_rev.get(sep, "yes")
            st.session_state.is_auto_pay       = yn2_rev.get(auto, False)
            st.session_state.step = 4
            st.rerun()


def page_expenses():
    render_header()
    render_progress(4)

    st.markdown(f"""
    <div class="step-card">
      <div class="step-card-title">{T("exp_title")}</div>
      <div class="step-card-desc">{T("exp_desc")}</div>
    </div>
    """, unsafe_allow_html=True)

    def _ei(label, saved_key, placeholder="0", widget_key=None):
        """Expense text input helper."""
        saved = st.session_state.get(saved_key, "")
        raw = st.text_input(label, value=saved, placeholder=placeholder, key=widget_key or f"_ti_{saved_key}")
        v = parse_money(raw)
        if v > 0: st.caption(f"📌 {fmt(v)}")
        return v, raw

    section_label(T("exp_title"))
    col1, col2 = st.columns(2)
    with col1:
        housing,  r_h  = _ei(T("f_housing"),   "_s_e_h",  "1 500 000", "_e_h")
        food,     r_f  = _ei(T("f_food"),       "_s_e_f",  "800 000",   "_e_f")
    with col2:
        transport,r_tr = _ei(T("f_transport"),  "_s_e_tr", "200 000",   "_e_tr")
        other,    r_oe = _ei(T("f_other_ess"),  "_s_e_oe", "0",         "_e_oe")

    has_oo = st.radio(T("f_one_off_q"), [T("no"), T("yes")],
                      index=1 if st.session_state.has_one_off else 0,
                      key="_e_hoo", horizontal=True)
    oo_amt, r_oo = 0.0, ""
    if has_oo == T("yes"):
        oo_amt, r_oo = _ei(T("f_one_off_amt"), "_s_e_oo", "500 000", "_e_oo")

    st.write("")
    with st.expander(T("flex_label"), expanded=False):
        tip(T("flex_desc"))
        col3, col4 = st.columns(2)
        with col3:
            ent,  r_en = _ei(T("f_entertain"), "_s_e_en", "0", "_e_en")
            shop, r_sh = _ei(T("f_shopping"),  "_s_e_sh", "0", "_e_sh")
        with col4:
            subs, r_su = _ei(T("f_subs"),  "_s_e_su", "0", "_e_su")
            sprt, r_sp = _ei(T("f_sport"), "_s_e_sp", "0", "_e_sp")

    st.write("")
    col_b, col_n = st.columns(2)
    with col_b:
        if st.button(T("btn_back"), use_container_width=True, key="back_e"):
            st.session_state.step = 3
            st.rerun()
    with col_n:
        if st.button(T("btn_calc"), use_container_width=True, key="calc_e"):
            st.session_state.housing          = int(housing)
            st.session_state.food             = int(food)
            st.session_state.transport        = int(transport)
            st.session_state.other_essential  = int(other)
            st.session_state.has_one_off      = (has_oo == T("yes"))
            st.session_state.one_off_amount   = int(oo_amt)
            st.session_state.entertainment    = int(ent)
            st.session_state.shopping         = int(shop)
            st.session_state.subscriptions    = int(subs)
            st.session_state.sport_hobbies    = int(sprt)
            # Persist raw strings
            for k, v in [("_s_e_h",r_h),("_s_e_f",r_f),("_s_e_tr",r_tr),("_s_e_oe",r_oe),
                         ("_s_e_oo",r_oo),("_s_e_en",r_en),("_s_e_sh",r_sh),
                         ("_s_e_su",r_su),("_s_e_sp",r_sp)]:
                st.session_state[k] = v
            _run_calculation()
            st.session_state.step = 5
            st.rerun()


def _run_calculation():
    s = st.session_state
    credit_amount = float(s.credit_amount)
    monthly_income = float(s.monthly_income)
    annual_rate = float(s.annual_rate)
    term_months = int(s.term_months)

    if s.know_monthly and s.monthly_payment_input > 0:
        monthly_payment = float(s.monthly_payment_input)
    else:
        monthly_payment = calculate_monthly_payment(credit_amount, annual_rate, term_months)

    if s.know_total and s.total_repayment_input > 0:
        total_repayment = float(s.total_repayment_input)
    else:
        total_repayment = calculate_total_repayment(monthly_payment, term_months)

    essential_expenses = (
        float(s.housing) + float(s.food) + float(s.transport) +
        float(s.other_essential) + (float(s.one_off_amount) if s.has_one_off else 0)
    )
    flexible_expenses = (
        float(s.entertainment) + float(s.shopping) +
        float(s.subscriptions) + float(s.sport_hobbies)
    )

    data = {
        "credit_amount": credit_amount,
        "monthly_payment": monthly_payment,
        "total_repayment": total_repayment,
        "annual_rate": annual_rate,
        "term_months": term_months,
        "monthly_income": monthly_income,
        "own_balance": float(s.own_balance),
        "existing_payments": float(s.existing_payments) if s.has_existing_loans else 0.0,
        "essential_expenses": essential_expenses,
        "flexible_expenses": flexible_expenses,
        "comfort_buffer": float(s.comfort_buffer),
        "first_payment_date": s.first_payment_date,
        "next_salary_date": s.next_salary_date,
        "salary_stability": s.salary_stability,
        "can_delay_handle": s.can_delay_handle,
        "has_existing_loans": s.has_existing_loans,
        "new_for_old": s.new_for_old,
        "know_total_repayment": s.know_total,
        "penalty_knowledge": s.penalty_knowledge,
        "fund_separation": s.fund_separation,
        "is_auto_pay": s.is_auto_pay,
        "credit_purpose": s.credit_purpose,
        "has_one_off_expense": s.has_one_off,
    }
    result = calculate_pressure_score(data)
    s.result = result
    s.data = data


def page_result():
    render_header()
    render_progress(5)

    result = st.session_state.result
    data   = st.session_state.data

    if result is None or data is None:
        st.warning(T("v_incomplete"))
        if st.button(T("btn_back")):
            st.session_state.step = 4
            st.rerun()
        return

    score  = result["score"]
    level  = result["level"]
    timing = result["timing"]
    ml     = result["money_left"]
    pti    = result["pti"]
    tdti   = result["tdti"]
    buf    = data["comfort_buffer"]

    # ── HERO
    st.markdown(f"""
    <div class="result-hero {level}">
      <span class="result-chip {level}">{result['level_label']}</span>
      <div class="result-title">{T(f'res_title_{level}')}</div>
      <div class="result-text">{T(f'res_text_{level}')}</div>
      <div class="score-wrap">
        <div class="score-row">
          <span class="score-label">{T('score_label')}</span>
          <span class="score-val">{score} / 100</span>
        </div>
        <div class="score-bar">
          <div class="score-fill {level}" style="width:{score}%"></div>
        </div>
        <div style="display:flex;gap:14px;margin-top:8px;flex-wrap:wrap">
          <span style="font-size:11px;font-weight:700;color:#0d9488">▉ 0–24</span>
          <span style="font-size:11px;font-weight:700;color:#b45309">▉ 25–49</span>
          <span style="font-size:11px;font-weight:700;color:#c2410c">▉ 50–74</span>
          <span style="font-size:11px;font-weight:700;color:#b91c1c">▉ 75–100</span>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    # ── SUMMARY
    st.markdown(f"### 📋 {T('summary_title')}")
    mp_cls = "neg" if data["monthly_payment"] > data["monthly_income"]*0.35 else ""
    ml_cls = "pos" if ml >= 0 else "neg"
    pti_cls = "neg" if pti > 0.30 else ""
    tdti_cls = "neg" if tdti > 0.45 else ""

    metric_grid(
        (T("m_credit"),   fmt(data["credit_amount"]),       ""),
        (T("m_monthly"),  fmt(data["monthly_payment"]),     mp_cls),
    )
    metric_grid(
        (T("m_total"),    fmt(data["total_repayment"]),     ""),
        (T("m_income"),   fmt(data["monthly_income"]),      ""),
    )
    metric_grid(
        (T("m_essential"),fmt(data["essential_expenses"]),  ""),
        (T("m_existing"), fmt(data["existing_payments"]),   ""),
    )
    metric_grid(
        (T("m_left"),     fmt(ml),                          ml_cls),
        (T("m_flex"),     fmt(data["flexible_expenses"]) if data["flexible_expenses"]>0 else "—", ""),
    )
    metric_grid(
        (T("m_pti"),  f"{round(pti*100)}%",  pti_cls),
        (T("m_tdti"), f"{round(tdti*100)}%", tdti_cls),
    )
    metric_grid(
        (T("timing_label"), timing["label"], ""),
        (T("timing_score"), f"{timing['score']} pts", "neg" if timing["score"]>=15 else ""),
    )

    if ml < 0:
        st.markdown(f'<div class="val-error">⚠ {T("shortage_msg")} {fmt(abs(ml))}.</div>', unsafe_allow_html=True)
    if buf > 0:
        if ml < buf:
            st.warning(T("below_buffer").format(fmt(buf - ml), fmt(buf)))
        else:
            st.success(T("above_buffer").format(fmt(buf)))

    # ── AI BOX
    drivers = build_risk_drivers(result, data)
    items_html = ""
    for icon, text in drivers:
        items_html += f'<div class="ai-item"><div class="ai-icon-sm ai-warn">{icon}</div><span>{text}</span></div>'
    if not items_html:
        items_html = f'<div class="ai-item"><div class="ai-icon-sm" style="background:#d1fae5;color:#0d9488">✓</div><span>{T("ai_no_drivers")}</span></div>'

    st.markdown(f"""
    <div class="ai-box">
      <div class="ai-box-header">
        <div class="ai-icon">AI</div>
        <div>
          <div class="ai-box-title">{T('ai_title')}</div>
          <div class="ai-box-sub">{T('ai_sub')}</div>
        </div>
      </div>
      <div class="ai-section">
        <div class="ai-section-label">{T('ai_drivers')}</div>
        {items_html}
      </div>
    </div>
    """, unsafe_allow_html=True)

    # ── RECOMMENDATION
    st.markdown(f"### {T('rec_title')}")
    st.markdown(build_recommendation(result, data))

    # ── BREAKDOWN
    with st.expander(T("breakdown_title"), expanded=False):
        tip(T("ai_sub"))
        breakdown = [
            ("A. " + T("m_pti"),        result["pti_score"]),
            ("B. " + T("m_tdti"),       result["tdti_score"]),
            ("C. " + T("m_left"),       result["left_score"]),
            ("D+E. " + T("timing_label"), result["timing_score"]),
            ("F. " + T("f_existing_q"), result["existing_score"]),
            ("G. " + T("f_new_for_old"),result["new_for_old_score"]),
            ("H. " + T("f_know_total"), result["unknown_total_score"]),
            ("I. " + T("f_penalty"),    result["penalty_score"]),
            ("K. " + T("f_separation"), result["separation_score"]),
            ("L. " + T("f_autopay"),    result["auto_pay_score"]),
            ("M. " + T("f_purpose"),    result["non_urgent_score"]),
            ("N. " + T("f_one_off_q"),  result["one_off_score"]),
        ]
        for label, pts in breakdown:
            bar = int((pts / 45) * 100)
            color = "#2563eb" if pts==0 else ("#b91c1c" if pts>=20 else "#b45309" if pts>=8 else "#c2410c")
            st.markdown(f"""
            <div style="margin-bottom:8px">
              <div style="display:flex;justify-content:space-between;font-size:13px;color:#1e3356;margin-bottom:3px">
                <span>{label}</span><span style="font-weight:800;color:{color}">{pts} pts</span>
              </div>
              <div style="height:6px;background:#dce8f8;border-radius:999px;overflow:hidden">
                <div style="width:{bar}%;height:100%;background:{color};border-radius:999px"></div>
              </div>
            </div>""", unsafe_allow_html=True)
        st.markdown(f"""
        <div style="margin-top:10px;padding-top:10px;border-top:1px solid #dde5f4;
             display:flex;justify-content:space-between;font-family:'JetBrains Mono',monospace;
             font-size:15px;font-weight:800;color:#0c1829">
          <span>{T('score_label')}</span><span>{score} / 100</span>
        </div>""", unsafe_allow_html=True)

    # ── WHAT-IF
    st.markdown(f"### {T('wi_title')}")
    tip(T("wi_tip"))

    col_w1, col_w2 = st.columns(2)
    with col_w1:
        st.markdown(f'<div class="wi-box"><div class="wi-title">{T("wi_amt_title")}</div>'
                    f'<div class="wi-desc">{T("wi_amt_desc")}</div>', unsafe_allow_html=True)
        wi_amt_raw = st.text_input("wi_amt_label", placeholder="3 000 000",
                                   label_visibility="collapsed", key="wi_a_txt")
        wi_amt = parse_money(wi_amt_raw)
        if st.button(T("wi_recalc"), key="btn_wa"):
            if wi_amt > 0:
                mp_new = calculate_monthly_payment(wi_amt, data["annual_rate"], data["term_months"])
                left_new = data["monthly_income"] + data["own_balance"] - data["existing_payments"] - mp_new - data["essential_expenses"]
                pti_new = safe_divide(mp_new, data["monthly_income"])
                cls_l = "wi-pos" if left_new > ml else "wi-neg"
                cls_m = "wi-pos" if mp_new < data["monthly_payment"] else "wi-neg"
                st.markdown(f'<div class="wi-result">'
                            f'{T("m_monthly")}: <strong class="{cls_m}">{fmt(mp_new)}</strong><br>'
                            f'{T("m_left")}: <strong class="{cls_l}">{fmt(left_new)}</strong><br>'
                            f'<small>{T("m_pti")}: {round(pti_new*100)}%</small></div>', unsafe_allow_html=True)
            else:
                st.warning(T("v_credit"))
        st.markdown("</div>", unsafe_allow_html=True)

    with col_w2:
        st.markdown(f'<div class="wi-box"><div class="wi-title">{T("wi_term_title")}</div>'
                    f'<div class="wi-desc">{T("wi_term_desc")}</div>', unsafe_allow_html=True)
        wi_term_raw = st.text_input("wi_term_label", placeholder=str(data["term_months"]+6),
                                    label_visibility="collapsed", key="wi_t_txt")
        wi_term_val = int(parse_money(wi_term_raw)) if parse_money(wi_term_raw) > 0 else data["term_months"]+6
        if st.button(T("wi_recalc"), key="btn_wt"):
            mp_new = calculate_monthly_payment(data["credit_amount"], data["annual_rate"], wi_term_val)
            tr_new = calculate_total_repayment(mp_new, wi_term_val)
            left_new = data["monthly_income"] + data["own_balance"] - data["existing_payments"] - mp_new - data["essential_expenses"]
            cls_m = "wi-pos" if mp_new < data["monthly_payment"] else "wi-neg"
            cls_l = "wi-pos" if left_new > ml else "wi-neg"
            st.markdown(f'<div class="wi-result">'
                        f'{T("m_monthly")}: <strong class="{cls_m}">{fmt(mp_new)}</strong><br>'
                        f'{T("m_total")}: <strong>{fmt(tr_new)}</strong><br>'
                        f'{T("m_left")}: <strong class="{cls_l}">{fmt(left_new)}</strong><br>'
                        f'<small>{T("wi_term_warn")}</small></div>', unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    col_w3, col_w4 = st.columns(2)
    with col_w3:
        st.markdown(f'<div class="wi-box"><div class="wi-title">{T("wi_flex_title")}</div>'
                    f'<div class="wi-desc">{T("wi_flex_desc")}</div>', unsafe_allow_html=True)
        wi_flex_raw = st.text_input("wi_flex_label", placeholder="200 000",
                                    label_visibility="collapsed", key="wi_f_txt")
        wi_flex = parse_money(wi_flex_raw)
        if st.button(T("wi_recalc"), key="btn_wf"):
            if wi_flex > 0:
                left_new = ml + wi_flex
                cls_l = "wi-pos" if left_new > ml else "wi-neg"
                note = f'<br><small class="wi-pos">{T("wi_buffer_ok")}</small>' if (buf>0 and left_new>=buf and ml<buf) else ""
                st.markdown(f'<div class="wi-result">'
                            f'{T("m_left")}: <strong class="{cls_l}">{fmt(left_new)}</strong>{note}</div>', unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_w4:
        st.markdown(f'<div class="wi-box"><div class="wi-title">{T("wi_income_title")}</div>'
                    f'<div class="wi-desc">{T("wi_income_desc")}</div>', unsafe_allow_html=True)
        wi_inc_raw = st.text_input("wi_inc_label", placeholder="500 000",
                                   label_visibility="collapsed", key="wi_i_txt")
        wi_inc = parse_money(wi_inc_raw)
        if st.button(T("wi_recalc"), key="btn_wi"):
            if wi_inc > 0:
                left_new = ml + wi_inc
                inc_new  = data["monthly_income"] + wi_inc
                pti_new  = safe_divide(data["monthly_payment"], inc_new)
                cls_l = "wi-pos" if left_new > ml else "wi-neg"
                st.markdown(f'<div class="wi-result">'
                            f'{T("m_left")}: <strong class="{cls_l}">{fmt(left_new)}</strong><br>'
                            f'<small>{T("m_pti")}: {round(pti_new*100)}%</small></div>', unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    st.write("")
    st.markdown(f"""
    <div class="disclaimer">
      <strong>{T('disclaimer')}</strong>
      {T('disclaimer_text')}
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    col_restart, _ = st.columns([1, 2])
    with col_restart:
        if st.button(T("btn_restart"), use_container_width=True, key="restart"):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()

# ═══════════════════════════════════════════════════════════════
# ROUTER
# ═══════════════════════════════════════════════════════════════
def main():
    init_state()
    inject_css()

    if st.session_state.lang is None:
        page_lang()
    elif st.session_state.step == 0:
        page_intro()
    elif st.session_state.step == 1:
        page_credit()
    elif st.session_state.step == 2:
        page_income()
    elif st.session_state.step == 3:
        page_control()
    elif st.session_state.step == 4:
        page_expenses()
    elif st.session_state.step == 5:
        page_result()
    else:
        st.session_state.step = 0
        st.rerun()

if __name__ == "__main__":
    main()
