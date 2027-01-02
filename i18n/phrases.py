phrases = {
    "ru": {
        "companies": "🏢 Компании",
        "contracts": "📄 Договоры",
        "add_company": "➕ Добавить компанию",
        "add_contract": "📝 Добавить договор",
        "reports": "📊 Отчёты",
        "charts": "📈 Графики",
        "language": "🌐 Язык",
        "greeting": "<b>Здравствуйте {name}!</b>",
        "choice": "<b>Выберите язык:</b>",
        "confirmation": "Язык сохранён!",
        "menu_updated": "Меню обновлён!",
        "cancel": "Отмена",
        "ask_company": "<b>Как называется компания?</b>",
        "company_added": "<b>Компания добавлена: {name}</b>",
        "company_exists": "<i>Компания с таким названием уже существует!</i>",
        "company_invalid": "<i>Название компании пустое или слишком длинное</i>",
        "cancelled": "Отменено",
        "timeout": "<i>Перезапущено — вы были неактивны</i>"
    },
    "en": {
        "companies": "🏢 Companies",
        "contracts": "📄 Contracts",
        "add_company": "➕ Add company",
        "add_contract": "📝 Add contract",
        "reports": "📊 Reports",
        "charts": "📈 Charts",
        "language": "🌐 Language",
        "greeting": "<b>Hi! {name}!</b>",
        "choice": "<b>Choose the language:</b>",
        "confirmation": "Language saved!",
        "menu_updated": "Menu updated!",
        "cancel": "Cancel",
        "ask_company": "<b>What's the name of the company?</b>",
        "company_added": "<b>Company added: {name}</b>",
        "company_exists": "<i>Company name exists!</i>",
        "company_invalid": "<i>Company name is either blank or too long</i>",
        "cancelled": "Cancelled",
        "timeout": "<i>Restarted, you were inactive</i>"
    },
}

def get_phrase(lang, key):
    return phrases[lang][key]