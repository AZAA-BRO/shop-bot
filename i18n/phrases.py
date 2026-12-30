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
        "menu_updated": "Меню обновлён!"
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
        "menu_updated": "Menu updated!"
    },
}

def get_phrase(lang, key):
    return phrases[lang][key]