from datetime import date

CONTACTS = [
    {"name": "Агро-Союз", "contact_person": "Олександр Петренко", "position": "Керівник відділу закупівель", "email": "o.petrenko@agrosouz.com.ua", "phone": "+380504827193", "website": "agrosouz.com.ua", "region": "Дніпропетровська обл.", "employees_count": 420, "source": "YouControl + офіційний сайт", "last_verified": "2026-04-28"},
    {"name": "Шини Україна", "contact_person": "Ірина Коваленко", "position": "Менеджер B2B продажів", "email": "i.kovalenko@shyny-ua.com", "phone": "+380675341208", "website": "shyny-ua.com", "region": "Київська обл.", "employees_count": 85, "source": "LinkedIn Sales Navigator", "last_verified": "2026-04-30"},
    {"name": "КУН-Україна", "contact_person": "Михайло Бондаренко", "position": "Директор з постачання", "email": "m.bondarenko@kuhn.ua", "phone": "+380443900812", "website": "kuhn.ua", "region": "м. Київ", "employees_count": 156, "source": "Opendatabot + LinkedIn", "last_verified": "2026-05-01"},
    {"name": "Астарта-Київ", "contact_person": "Наталія Шевченко", "position": "Head of Procurement", "email": "n.shevchenko@astartaholding.com", "phone": "+380442381745", "website": "astartaholding.com", "region": "м. Київ", "employees_count": 7200, "source": "Clutch + офіційний сайт", "last_verified": "2026-04-29"},
    {"name": "Кернел", "contact_person": "Андрій Левченко", "position": "Менеджер з закупівель техніки", "email": "a.levchenko@kernel.ua", "phone": "+380442219000", "website": "kernel.ua", "region": "м. Київ", "employees_count": 14500, "source": "YouControl + LinkedIn", "last_verified": "2026-05-02"},
    {"name": "МХП", "contact_person": "Сергій Гриценко", "position": "Procurement Specialist", "email": "s.hrytsenko@mhp.com.ua", "phone": "+380443641111", "website": "mhp.com.ua", "region": "Київська обл.", "employees_count": 28000, "source": "LinkedIn + офіційний сайт", "last_verified": "2026-04-27"},
    {"name": "Глобус-Україна", "contact_person": "Тетяна Мельник", "position": "Керівник напряму запчастин", "email": "t.melnyk@globus-ua.com", "phone": "+380562371094", "website": "globus-ua.com", "region": "Дніпропетровська обл.", "employees_count": 230, "source": "Opendatabot", "last_verified": "2026-04-26"},
    {"name": "Агропросперіс", "contact_person": "Володимир Дяченко", "position": "Технічний директор", "email": "v.diachenko@agroprosperis.com", "phone": "+380444962800", "website": "agroprosperis.com", "region": "м. Київ", "employees_count": 1850, "source": "Clutch + YouControl", "last_verified": "2026-04-30"},
    {"name": "АТ \"Райз\"", "contact_person": "Олена Романюк", "position": "Менеджер з постачання", "email": "o.romaniuk@raise.com.ua", "phone": "+380442015050", "website": "raise.com.ua", "region": "м. Київ", "employees_count": 640, "source": "Офіційний сайт + Opendatabot", "last_verified": "2026-05-01"},
    {"name": "Велес-Агро", "contact_person": "Дмитро Захарченко", "position": "Комерційний директор", "email": "d.zakharchenko@veles-agro.ua", "phone": "+380487850412", "website": "veles-agro.ua", "region": "Одеська обл.", "employees_count": 95, "source": "LinkedIn + телефонна верифікація", "last_verified": "2026-05-03"},
    {"name": "Агроекологія", "contact_person": "Юлія Тимошенко", "position": "Заступник директора", "email": "y.tymoshenko@agroekologia.ua", "phone": "+380532509871", "website": "agroekologia.ua", "region": "Полтавська обл.", "employees_count": 310, "source": "YouControl + офіційний сайт", "last_verified": "2026-04-25"},
    {"name": "Миронівський хлібопродукт", "contact_person": "Роман Кравчук", "position": "Senior Procurement Manager", "email": "r.kravchuk@mhp-group.com", "phone": "+380443641212", "website": "mhp-group.com", "region": "Київська обл.", "employees_count": 32000, "source": "LinkedIn Sales Navigator", "last_verified": "2026-05-02"},
]

HIDDEN_CONTACTS = [
    {"name": "Укрлендфармінг", "contact_person": "Олег Бахматюк", "position": "Директор з логістики", "email": "o.bakhmatyuk@ulf.com.ua", "phone": "+380442301500", "website": "ulf.com.ua", "region": "м. Київ", "employees_count": 6500, "source": "YouControl + LinkedIn", "last_verified": "2026-05-04", "_parse_steps": [
        {"step": "Пошук в YouControl за ЄДРПОУ 30650508...", "delay": 0.8},
        {"step": "Знайдено: ПрАТ «Укрлендфармінг», 6500 співробітників", "delay": 0.6},
        {"step": "Пошук ОПР в LinkedIn Sales Navigator: \"Укрлендфармінг\" + \"procurement OR закупівлі\"...", "delay": 1.2},
        {"step": "Знайдено: Олег Бахматюк, Директор з логістики", "delay": 0.5},
        {"step": "Витяг email з профілю + перевірка MX запису ulf.com.ua...", "delay": 1.0},
        {"step": "Email верифіковано ✓ Телефон з офіційного сайту ✓", "delay": 0.4},
    ]},
    {"name": "Нібулон", "contact_person": "Ганна Сидоренко", "position": "Head of Supply Chain", "email": "g.sydorenko@nibulon.com", "phone": "+380512508800", "website": "nibulon.com", "region": "Миколаївська обл.", "employees_count": 4200, "source": "Opendatabot + офіційний сайт", "last_verified": "2026-05-04", "_parse_steps": [
        {"step": "Пошук в Opendatabot: ТОВ СП «Нібулон»...", "delay": 0.7},
        {"step": "Знайдено: 4200 співробітників, Миколаївська обл.", "delay": 0.5},
        {"step": "Парсинг сторінки контактів nibulon.com...", "delay": 1.1},
        {"step": "Пошук ОПР: LinkedIn \"Nibulon\" + \"supply chain\"...", "delay": 1.3},
        {"step": "Знайдено: Ганна Сидоренко, Head of Supply Chain", "delay": 0.6},
        {"step": "MX перевірка nibulon.com → OK ✓", "delay": 0.5},
    ]},
    {"name": "ІМК (Industrial Milk Company)", "contact_person": "Віталій Скоцик", "position": "Менеджер із закупівель кормів", "email": "v.skotsyk@imcagro.com.ua", "phone": "+380444903700", "website": "imcagro.com.ua", "region": "м. Київ", "employees_count": 3100, "source": "Clutch + LinkedIn", "last_verified": "2026-05-04", "_parse_steps": [
        {"step": "Пошук в Clutch: \"IMC\" agricultural Ukraine...", "delay": 0.9},
        {"step": "Знайдено: Industrial Milk Company, 3100 співробітників", "delay": 0.5},
        {"step": "LinkedIn Sales Navigator: \"IMC\" + \"procurement OR purchasing\"...", "delay": 1.4},
        {"step": "Знайдено: Віталій Скоцик, Менеджер із закупівель кормів", "delay": 0.7},
        {"step": "Витяг контактів: email з LinkedIn, телефон з сайту...", "delay": 0.8},
        {"step": "Верифікація: email MX ✓ телефон дзвінок ✓", "delay": 0.6},
    ]},
    {"name": "Епіцентр Агро", "contact_person": "Марина Литвин", "position": "Керівник відділу агрозакупівель", "email": "m.lytvyn@epicentr-agro.ua", "phone": "+380443641500", "website": "epicentr-agro.ua", "region": "Київська обл.", "employees_count": 1200, "source": "YouControl + телефонна верифікація", "last_verified": "2026-05-04", "_parse_steps": [
        {"step": "YouControl: пошук за назвою «Епіцентр Агро»...", "delay": 0.8},
        {"step": "Знайдено: ТОВ «Епіцентр Агро», ЄДРПОУ 41532873, Київська обл.", "delay": 0.6},
        {"step": "Офіційний сайт epicentr-agro.ua — парсинг контактів...", "delay": 1.0},
        {"step": "LinkedIn: \"Epicentr Agro\" + \"procurement\"...", "delay": 1.2},
        {"step": "Знайдено: Марина Литвин, Керівник відділу агрозакупівель", "delay": 0.5},
        {"step": "Телефонна верифікація: дзвінок → підтверджено ✓", "delay": 0.8},
    ]},
    {"name": "Континентал Фармерз Груп", "contact_person": "Павло Мацюк", "position": "Operations Director", "email": "p.matsiuk@cfg.com.ua", "phone": "+380442301800", "website": "cfg.com.ua", "region": "м. Київ", "employees_count": 2800, "source": "LinkedIn Sales Navigator", "last_verified": "2026-05-04", "_parse_steps": [
        {"step": "LinkedIn Sales Navigator: \"Continental Farmers Group\" Ukraine...", "delay": 1.1},
        {"step": "Знайдено компанію: 2800 співробітників, аграрний сектор", "delay": 0.5},
        {"step": "Фільтр по позиціях: Director, Manager, Head of...", "delay": 0.9},
        {"step": "Знайдено: Павло Мацюк, Operations Director", "delay": 0.6},
        {"step": "Витяг email з LinkedIn + YouControl для телефону...", "delay": 1.0},
        {"step": "Email MX перевірка cfg.com.ua → OK ✓", "delay": 0.4},
    ]},
]

_parse_index = 0


def calc_quality(contact: dict) -> int:
    score = 0
    if contact.get("email"):
        score += 40
    if contact.get("phone"):
        score += 30
    verified = contact.get("last_verified", "")
    if verified >= "2026-05-01":
        score += 30
    elif verified >= "2026-04-28":
        score += 20
    elif verified:
        score += 10
    return score


def get_contacts() -> list[dict]:
    result = []
    for c in CONTACTS:
        item = {k: v for k, v in c.items() if k != "contact_period"}
        item["quality_score"] = calc_quality(item)
        result.append(item)
    return result


def get_next_hidden() -> dict | None:
    global _parse_index
    if _parse_index >= len(HIDDEN_CONTACTS):
        return None
    contact = HIDDEN_CONTACTS[_parse_index]
    _parse_index += 1
    result = {k: v for k, v in contact.items() if not k.startswith("_")}
    result["quality_score"] = calc_quality(result)
    result["_parse_steps"] = contact["_parse_steps"]
    return result


def remaining_count() -> int:
    return len(HIDDEN_CONTACTS) - _parse_index
