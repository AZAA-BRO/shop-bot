phrases = {
    "ru": {
        "companies": "🏢 Компании",
        "contracts": "📄 Договоры",
        "add_company": "➕ Добавить компанию",
        "add_contract": "📝 Добавить договор",
        "reports": "📊 Отчёты",
        "charts": "📈 Графики",
        "language": "🌐 Язык",
    },
    "en": {
        "companies": "🏢 Companies",
        "contracts": "📄 Contracts",
        "add_company": "➕ Add company",
        "add_contract": "📝 Add contract",
        "reports": "📊 Reports",
        "charts": "📈 Charts",
        "language": "🌐 Language",
    },
}

def get_phrase(lang, key):
    return phrases[lang][key]