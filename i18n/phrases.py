phrases = {
    "ru": {
        "companies": "🏢 Компании",
        "contracts": "📄 Договоры",
        "add_company": "➕ Добавить компанию",
        "add_contract": "📝 Добавить договор",
        "reports": "📊 Отчёты",
        "charts": "📈 Графики",
        "language": "🌐 Язык",
        "greeting": "<b>Здравствуйте {name}!</b>"
    },
    "en": {
        "companies": "🏢 Companies",
        "contracts": "📄 Contracts",
        "add_company": "➕ Add company",
        "add_contract": "📝 Add contract",
        "reports": "📊 Reports",
        "charts": "📈 Charts",
        "language": "🌐 Language",
        "greeting": "<b>Hi! {name}!</b>"
    },
}

def get_phrase(lang, key):
    return phrases[lang][key]