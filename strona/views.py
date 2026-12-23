from django.shortcuts import render

PROFILE = {
    'site_name': 'Omnie',
    'name': 'Patryk Stąpór',
    'role': 'Programista',
    'headline': 'Buduję aplikacje, które da się uruchomić i zrozumieć.',
    'intro': (
        'Nazywam się Patryk Stąpór. Jestem programistą i absolwentem '
        'Politechniki Świętokrzyskiej. Pracowałem jako programista C#, '
        'a obecnie zajmuję się wsparciem IT. Poruszam się na wózku '
        'inwalidzkim i interesuje mnie przede wszystkim praca zdalna.'
    ),
    'github_url': 'https://github.com/patrykstapor',
    'github_handle': 'patrykstapor',
    'linkedin_url': 'https://www.linkedin.com/in/patryk-st%C4%85p%C3%B3r-033b64165/',
    'email': 'patrykstapor16@gmail.com',
}

EDUCATION = {
    'school': 'Politechnika Świętokrzyska',
    'field': 'Informatyka',
    'detail': 'Ukończone studia na kierunku informatyka.',
}

EXPERIENCE = [
    {
        'period': 'Listopad 2020 – obecnie',
        'company': 'EPO-TRANS',
        'role': 'Wsparcie IT',
        'detail': 'Wsparcie IT w firmie EPO-TRANS.',
    },
    {
        'period': 'Październik 2019 – kwiecień 2020',
        'company': 'Fabryka Wag Kalisto',
        'role': 'Programista C#',
        'detail': 'Praca jako programista C# w Fabryce Wag Kalisto.',
    },
]

SKILLS = [
    {
        'name': 'C#',
        'detail': 'Programowanie aplikacji w pracy zawodowej.',
    },
    {
        'name': 'Python',
        'detail': 'Skrypty, aplikacje okienkowe i logika po stronie serwera.',
    },
    {
        'name': 'Django',
        'detail': 'Strony i aplikacje webowe z szablonami, widokami i routingiem.',
    },
    {
        'name': 'Flask',
        'detail': 'Lekkie serwisy i prototypy stron z formularzami.',
    },
    {
        'name': 'HTML i CSS',
        'detail': 'Układ, typografia i czytelny interfejs na komputerze i telefonie.',
    },
    {
        'name': 'JavaScript',
        'detail': 'Drobne interakcje w przeglądarce, bez zbędnego ciężaru.',
    },
    {
        'name': 'Git',
        'detail': 'Wersjonowanie kodu i praca z repozytoriami.',
    },
]

PROJECTS = [
    {
        'name': 'Omnie',
        'stack': 'Django, HTML, CSS',
        'summary': (
            'Ta strona informacyjna. Przedstawia mnie jako programistę, '
            'pokazuje umiejętności, projekty i dane kontaktowe.'
        ),
        'url': '',
    },
    {
        'name': 'PrognozaPogody',
        'stack': 'Python, Open-Meteo',
        'summary': (
            'Okienkowy program, który pobiera prognozę pogody dla wybranego miasta '
            'i pokazuje ją w prostym interfejsie.'
        ),
        'url': 'https://github.com/patrykstapor/PrognozaPogody',
    },
]


def _context(**extra):
    data = {
        'profile': PROFILE,
        'skills': SKILLS,
        'projects': PROJECTS,
        'education': EDUCATION,
        'experience': EXPERIENCE,
    }
    data.update(extra)
    return data


def home(request):
    return render(request, 'strona/home.html', _context(page='home'))


def about(request):
    return render(request, 'strona/about.html', _context(page='about'))


def projects(request):
    return render(request, 'strona/projects.html', _context(page='projects'))


def contact(request):
    return render(request, 'strona/contact.html', _context(page='contact'))
