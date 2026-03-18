from __future__ import annotations

import random

import streamlit as st


st.set_page_config(
    page_title="Trening Tagow Aircall",
    page_icon="🏷️",
    layout="wide",
)


ALL_TAGS = [
    "Undecided",
    "Declared Renewal",
    "Success",
    "Fail",
    "Do not call",
    "Voicemail",
    "Number unavailable",
    "Need to call another time",
    "Do not send email",
    "Declared recurring",
    "Declared one-time",
    "Declared Upgrade",
    "TL014",
    "Other",
    "Caf Call",
    "Conversion attempt made",
]

CAMPAIGN_TAG_MAP = {
    "Kampania leadowa": "TL014",
    "Kampania renewal": "TL015",
    "Kampania upgrade": "TL016",
}

CAMPAIGN_TAG_OPTIONS = ["TL014", "TL015", "TL016"]
TRAINING_TAG_OPTIONS = list(dict.fromkeys(ALL_TAGS + CAMPAIGN_TAG_OPTIONS))


TAG_RULES = {
    "Undecided": "Uzyj, gdy padla prosba o wsparcie, ale darczynca nie podjal ostatecznej decyzji.",
    "Declared Renewal": "Uzyj, gdy darczynca zadeklarowal odnowienie.",
    "Success": "Uzyj tylko wtedy, gdy zadeklarowane dzialanie zostalo faktycznie potwierdzone.",
    "Fail": "Uzyj, gdy padla prosba o wsparcie, ale nie bylo konwersji.",
    "Do not call": "Uzyj, gdy osoba wyraznie prosi o brak dalszego kontaktu telefonicznego.",
    "Voicemail": "Uzyj, gdy nie doszlo do realnej rozmowy i wlaczyla sie poczta glosowa.",
    "Number unavailable": "Uzyj, gdy numer byl niedostepny albo bledny.",
    "Need to call another time": "Uzyj, gdy kontakt byl, ale wlasciwa prosba ma pasc pozniej.",
    "Do not send email": "Tag operacyjny dotyczacy preferencji kontaktu, nie wynik KPI.",
    "Declared recurring": "Uzyj, gdy darczynca zadeklarowal darowizne miesieczna.",
    "Declared one-time": "Uzyj, gdy darczynca zadeklarowal darowizne jednorazowa.",
    "Declared Upgrade": "Uzyj, gdy darczynca zadeklarowal podwyzszenie kwoty.",
    "TL014": "Przyklad tagu kampanii Salesforce. Taki tag laczy rozmowe z konkretna kampania, np. TL014, TL015, TL016.",
    "Other": "Tag awaryjny, tylko gdy zaden z pozostalych nie pasuje.",
    "Caf Call": "Tag wewnetrzny/biznesowy. Nie jest tagiem wyniku KPI.",
    "Conversion attempt made": "Uzyj, gdy rozmowca faktycznie zlozyl prosbe o wsparcie.",
}


SCENARIOS = [
    {
        "title": "Darowizna miesieczna zadeklarowana i potwierdzona",
        "campaign_type": "Kampania leadowa",
        "story": (
            "Odbyla sie rozmowa z darczynca. Padla prosba o darowizne miesieczna, "
            "darczynca sie zgodzil, a wszystko zostalo potwierdzone podczas rozmowy."
        ),
        "correct_tags": {"TL014", "Conversion attempt made", "Declared recurring", "Success"},
        "why": "Padla prosba, byla deklaracja miesieczna i zostala potwierdzona.",
    },
    {
        "title": "Darczynca mowi: moze pozniej",
        "campaign_type": "Kampania leadowa",
        "story": (
            "Odbyla sie pelna rozmowa i padla prosba o darowizne miesieczna. "
            "Darczynca nie powiedzial ani tak, ani nie, tylko poprosil o czas do namyslu."
        ),
        "correct_tags": {"TL014", "Conversion attempt made", "Undecided"},
        "why": "Padla prosba, ale nie bylo ostatecznej decyzji.",
    },
    {
        "title": "Darczynca odmowil po zlozeniu prosby",
        "campaign_type": "Kampania leadowa",
        "story": "Udalo sie dodzwonic, padla prosba o wsparcie i darczynca wyraznie odmowil.",
        "correct_tags": {"TL014", "Conversion attempt made", "Fail"},
        "why": "Padla prosba i zakonczyla sie bez konwersji.",
    },
    {
        "title": "Prosba o oddzwonienie przed zlozeniem prosby",
        "campaign_type": "Kampania leadowa",
        "story": (
            "Udalo sie dodzwonic, ale darczynca byl zajety i poprosil o telefon w innym terminie. "
            "Nie padla jeszcze wlasciwa prosba o wsparcie."
        ),
        "correct_tags": {"TL014", "Need to call another time"},
        "why": "Kontakt byl, ale nie bylo jeszcze proby konwersji.",
    },
    {
        "title": "Poczta glosowa",
        "campaign_type": "Kampania leadowa",
        "story": "Polaczenie trafilo na poczte glosowa. Nie bylo realnej rozmowy.",
        "correct_tags": {"TL014", "Voicemail"},
        "why": "Nie doszlo do realnego kontaktu.",
    },
    {
        "title": "Nieprawidlowy albo niedostepny numer",
        "campaign_type": "Kampania leadowa",
        "story": "Nie udalo sie polaczyc, bo numer byl niedostepny albo bledny.",
        "correct_tags": {"TL014", "Number unavailable"},
        "why": "To problem z dodzwonieniem, a nie wynik rozmowy.",
    },
    {
        "title": "Odnowienie zadeklarowane i potwierdzone",
        "campaign_type": "Kampania renewal",
        "story": (
            "To rozmowa w kampanii renewal. Padla prosba o odnowienie, darczynca sie zgodzil "
            "i odnowienie zostalo potwierdzone."
        ),
        "correct_tags": {"TL015", "Conversion attempt made", "Declared Renewal", "Success"},
        "why": "Padla prosba, byla deklaracja odnowienia i zostala potwierdzona.",
    },
    {
        "title": "Odnowienie plus upgrade zadeklarowane i potwierdzone",
        "campaign_type": "Kampania renewal",
        "story": (
            "Telefon dotyczyl odnowienia. W trakcie rozmowy darczynca odnowil wsparcie "
            "i zgodzil sie tez podniesc kwote. Obie rzeczy zostaly potwierdzone."
        ),
        "correct_tags": {
            "TL015",
            "Conversion attempt made",
            "Declared Renewal",
            "Declared Upgrade",
            "Success",
        },
        "why": "To przypadek mieszany: renewal plus upgrade, oba potwierdzone.",
    },
    {
        "title": "Upgrade zadeklarowany, ale jeszcze niepotwierdzony",
        "campaign_type": "Kampania upgrade",
        "story": (
            "Padla prosba o podwyzszenie kwoty i darczynca wstepnie sie zgodzil, "
            "ale proces nie zostal jeszcze potwierdzony."
        ),
        "correct_tags": {"TL016", "Conversion attempt made", "Declared Upgrade"},
        "why": "To zadeklarowany upgrade, ale jeszcze bez potwierdzonego sukcesu.",
    },
    {
        "title": "Prosba o brak dalszych telefonow",
        "campaign_type": "Kampania leadowa",
        "story": (
            "Udalo sie dodzwonic, osoba nie chciala oferty i wyraznie poprosila, "
            "zeby juz wiecej nie dzwonic."
        ),
        "correct_tags": {"TL014", "Conversion attempt made", "Fail", "Do not call"},
        "why": "Padla prosba, nie bylo konwersji, a dodatkowo osoba poprosila o brak dalszego kontaktu.",
    },
]


def reset_quiz() -> None:
    st.session_state.quiz_index = 0
    st.session_state.correct_answers = 0
    st.session_state.quiz_scored_current = False
    order = list(range(len(SCENARIOS)))
    random.shuffle(order)
    st.session_state.quiz_order = order


def init_state() -> None:
    if "quiz_order" not in st.session_state:
        reset_quiz()


def tag_feedback(selected: set[str], correct: set[str]) -> tuple[list[str], list[str], list[str]]:
    missing = sorted(correct - selected)
    extra = sorted(selected - correct)
    matched = sorted(selected & correct)
    return missing, extra, matched


init_state()

st.title("Trening Tagow Aircall")
st.caption("Cwicz tagowanie rozmow. Wybierz tagi, ktorych bys uzyl_a, a potem sprawdz odpowiedz.")

st.info(
    "Wazne: tagi typu `TL014`, `TL015`, `TL016` sa wymagane, bo lacza rozmowe z konkretna kampania w Salesforce. "
    "W praktyce do kazdej rozmowy trzeba dodac wlasciwy tag kampanii obok tagow wynikowych."
)

col_map_1, col_map_2, col_map_3 = st.columns(3)
col_map_1.metric("Lead campaign", CAMPAIGN_TAG_MAP["Kampania leadowa"])
col_map_2.metric("Renewal campaign", CAMPAIGN_TAG_MAP["Kampania renewal"])
col_map_3.metric("Upgrade campaign", CAMPAIGN_TAG_MAP["Kampania upgrade"])

with st.expander("Sciaga z tagow", expanded=False):
    for tag in ALL_TAGS:
        st.write(f"- `{tag}`: {TAG_RULES[tag]}")
    st.write(
        "- `TL014` / `TL015` / `TL016` i podobne: traktuj jako tag kampanii. "
        "Numer bedzie sie zmienial zalezne od tego, ktora kampanie aktualnie obslugujecie."
    )

mode = st.radio(
    "Tryb",
    options=["Cwiczenie", "Quiz"],
    horizontal=True,
)

if mode == "Cwiczenie":
    scenario = st.selectbox(
        "Wybierz scenariusz",
        options=SCENARIOS,
        format_func=lambda x: f"{x['title']} ({x['campaign_type']})",
    )
else:
    quiz_idx = st.session_state.quiz_index
    order = st.session_state.quiz_order
    scenario = SCENARIOS[order[quiz_idx]]
    st.write(
        f"Pytanie {quiz_idx + 1} z {len(SCENARIOS)} | "
        f"Aktualny wynik: {st.session_state.correct_answers}/{quiz_idx}"
    )

st.subheader(scenario["title"])
st.write(f"**Kampania:** {scenario['campaign_type']}")
st.write(scenario["story"])

selected_tags = st.multiselect(
    "Wybierz wszystkie tagi, ktorych bys uzyl_a",
    options=TRAINING_TAG_OPTIONS,
    default=[],
    help="Zaznacz zarowno tag kampanii Salesforce, jak i tagi wynikowe dla tej rozmowy.",
)

col1, col2 = st.columns(2)

with col1:
    if st.button("Sprawdz odpowiedz", use_container_width=True):
        selected = set(selected_tags)
        correct = set(scenario["correct_tags"])
        missing, extra, matched = tag_feedback(selected, correct)

        if selected == correct:
            st.success("Poprawnie.")
            if mode == "Quiz" and not st.session_state.get("quiz_scored_current", False):
                st.session_state.correct_answers += 1
                st.session_state.quiz_scored_current = True
        else:
            st.error("To jeszcze nie jest poprawna odpowiedz.")

        st.write(f"**Poprawne tagi:** {', '.join(sorted(correct))}")
        st.write(f"**Dlaczego:** {scenario['why']}")

        if matched:
            st.write(f"**Dobrze zaznaczone:** {', '.join(matched)}")
        if missing:
            st.write(f"**Brakuje:** {', '.join(missing)}")
        if extra:
            st.write(f"**Usun:** {', '.join(extra)}")

with col2:
    if mode == "Quiz":
        if st.button("Nastepne pytanie", use_container_width=True):
            if st.session_state.quiz_index < len(SCENARIOS) - 1:
                st.session_state.quiz_index += 1
                st.session_state.quiz_scored_current = False
            st.rerun()
    else:
        if st.button("Wylosuj kolejnosc scenariuszy", use_container_width=True):
            random.shuffle(SCENARIOS)
            st.rerun()

if mode == "Quiz" and st.session_state.quiz_index == len(SCENARIOS) - 1:
    st.markdown("---")
    st.write(
        f"Postep quizu: `{st.session_state.correct_answers}` poprawnych odpowiedzi z `{len(SCENARIOS)}` scenariuszy."
    )
    if st.button("Uruchom quiz od nowa", use_container_width=True):
        reset_quiz()
        st.session_state.quiz_scored_current = False
        st.rerun()

st.markdown("---")
st.subheader("Proste zasady tagowania")
st.write("- Do kazdej rozmowy dodaj wlasciwy tag kampanii Salesforce.")
st.write("- Mapowanie kampanii: `TL014 = lead`, `TL015 = renewal`, `TL016 = upgrade`.")
st.write("- Jesli padla wlasciwa prosba o wsparcie, dodaj `Conversion attempt made`.")
st.write("- Jesli darczynca cos zadeklarowal, dodaj odpowiedni tag `Declared ...`.")
st.write("- `Success` dodawaj tylko wtedy, gdy deklaracja zostala naprawde potwierdzona.")
st.write("- `Fail` uzywaj wtedy, gdy padla prosba, ale nie bylo konwersji.")
st.write("- `Need to call another time` uzywaj wtedy, gdy prosba jeszcze nie padla.")
