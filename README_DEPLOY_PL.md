# Jak udostepnic aplikacje telefundraiserom

Ten folder zawiera minimalna wersje aplikacji do wdrozenia online.

## Co jest w srodku

- `streamlit_app.py` - glowny plik aplikacji
- `requirements.txt` - lista potrzebnych bibliotek
- `runtime.txt` - wersja Pythona dla hostingu

## Najprostsza opcja: Streamlit Community Cloud

Ta opcja jest najlatwiejsza, bo:

- nie trzeba konfigurowac serwera
- dostajesz normalny link do przegladarki
- po zmianie kodu aplikacja moze sie sama zaktualizowac

Wedlug oficjalnej dokumentacji Streamlit:

- aplikacje wdraza sie z repozytorium GitHub
- po wdrozeniu dostajesz link `*.streamlit.app`
- aplikacja moze byc publiczna albo prywatna

Zrodla:

- https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy
- https://docs.streamlit.io/deploy/streamlit-community-cloud/share-your-app

## Krok po kroku

1. Utworz nowe repozytorium na GitHubie, na przyklad `tag-training-app`.
2. Wgraj do niego tylko pliki z tego folderu `tag_training_share`.
3. Wejdz na `https://share.streamlit.io/`.
4. Zaloguj sie przez GitHub.
5. Kliknij `Create app`.
6. Wybierz swoje repozytorium.
7. Jako plik startowy wybierz `streamlit_app.py`.
8. Kliknij `Deploy`.
9. Po kilku minutach dostaniesz link do aplikacji.

## Jak udostepnic link

Masz 2 proste warianty:

- publiczny: kazda osoba z linkiem moze otworzyc aplikacje
- prywatny: zapraszasz konkretne osoby przez e-mail

## Co polecam

Jesli to ma byc tylko trening wewnetrzny dla zespolu:

- wybierz aplikacje prywatna, jesli masz mala liczbe osob i chcesz kontrolowac dostep
- wybierz aplikacje publiczna, jesli wazniejsza jest prostota i szybki dostep bez logowania

## Ważna uwaga

Ta aplikacja nie zapisuje wynikow uzytkownikow do bazy. To znaczy:

- telefundraiser moze cwiczyc
- ale nie zobaczysz centralnie, kto ile zrobil i jaki mial wynik

Jesli chcesz, moge przygotowac nastepny krok:

1. wersje z prostym haslem na wejscie
2. wersje z zapisem wynikow do pliku lub Google Sheets
3. wersje z ladniejszym ekranem startowym i instrukcja dla zespolu
