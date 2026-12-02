"""Technical messages (errors and log lines) in English, Polish and French.

Each message follows the Home Assistant language: Polish and French for
those languages, English for any other.
"""

from __future__ import annotations

from typing import Any

from .const import localize

MESSAGES: dict[str, tuple[str, str, str]] = {
    # Cloud client
    "oauth_missing_login": (
        "No OAuth credentials. Sign in to the Xiaomi account first.",
        "Brak danych OAuth. Najpierw zaloguj konto Xiaomi.",
        "Aucun identifiant OAuth. Connectez d'abord le compte Xiaomi.",
    ),
    "oauth_missing_xiaomi_home": (
        "No OAuth credentials from the Xiaomi Home integration",
        "Brak danych OAuth integracji Xiaomi Home",
        "Aucun identifiant OAuth de l'intégration Xiaomi Home",
    ),
    "oauth_missing": (
        "No Xiaomi OAuth credentials",
        "Brak danych OAuth Xiaomi",
        "Aucun identifiant OAuth Xiaomi",
    ),
    "oauth_imported": (
        "Imported Xiaomi OAuth grant into the independent X20 Max store",
        "Zaimportowano dane OAuth Xiaomi do niezależnego magazynu X20 Max",
        "Autorisation OAuth Xiaomi importée dans le stockage indépendant du "
        "X20 Max",
    ),
    "oauth_refresh_timeout": (
        "Xiaomi OAuth refresh: request timed out",
        "Odświeżenie OAuth Xiaomi: przekroczono czas oczekiwania",
        "Renouvellement OAuth Xiaomi : délai d'attente dépassé",
    ),
    "oauth_refresh_failed": (
        "Xiaomi OAuth refresh failed ({error})",
        "Odświeżenie OAuth Xiaomi nie powiodło się ({error})",
        "Échec du renouvellement OAuth Xiaomi ({error})",
    ),
    "oauth_refresh_http": (
        "Xiaomi OAuth refresh: HTTP {status}",
        "Odświeżenie OAuth Xiaomi: HTTP {status}",
        "Renouvellement OAuth Xiaomi : HTTP {status}",
    ),
    "oauth_refresh_invalid": (
        "Xiaomi OAuth refresh: invalid response",
        "Odświeżenie OAuth Xiaomi: nieprawidłowa odpowiedź",
        "Renouvellement OAuth Xiaomi : réponse invalide",
    ),
    "oauth_refresh_rejected": (
        "Xiaomi rejected the OAuth refresh",
        "Xiaomi odrzuciło odświeżenie danych OAuth",
        "Xiaomi a refusé le renouvellement OAuth",
    ),
    "cloud_timeout": (
        "Xiaomi Cloud: request timed out",
        "Xiaomi Cloud: przekroczono czas oczekiwania",
        "Cloud Xiaomi : délai d'attente dépassé",
    ),
    "cloud_connection_error": (
        "Connection error with Xiaomi Cloud ({error})",
        "Błąd połączenia z Xiaomi Cloud ({error})",
        "Erreur de connexion au cloud Xiaomi ({error})",
    ),
    "cloud_http": (
        "Xiaomi Cloud returned HTTP {status}",
        "Xiaomi Cloud zwróciło HTTP {status}",
        "Le cloud Xiaomi a renvoyé HTTP {status}",
    ),
    "cloud_error": (
        "Xiaomi Cloud: {message}",
        "Xiaomi Cloud: {message}",
        "Cloud Xiaomi : {message}",
    ),
    "cloud_unknown_error": ("unknown error", "nieznany błąd", "erreur inconnue"),
    "cloud_invalid_response": (
        "invalid response",
        "nieprawidłowa odpowiedź",
        "réponse invalide",
    ),
    "property_code": (
        "MIoT {siid}.{piid}: code {code}",
        "MIoT {siid}.{piid}: kod {code}",
        "MIoT {siid}.{piid} : code {code}",
    ),
    "action_code": (
        "MIoT action {siid}.{aiid}: code {code}",
        "Akcja MIoT {siid}.{aiid}: kod {code}",
        "Action MIoT {siid}.{aiid} : code {code}",
    ),
    # Controller
    "action_failed_code": (
        "MIoT action {siid}.{aiid} failed: code {code}",
        "Akcja MIoT {siid}.{aiid} nie powiodła się: kod {code}",
        "L'action MIoT {siid}.{aiid} a échoué : code {code}",
    ),
    "action_failed": (
        "MIoT action {siid}.{aiid} failed: {error}",
        "Akcja MIoT {siid}.{aiid} nie powiodła się: {error}",
        "L'action MIoT {siid}.{aiid} a échoué : {error}",
    ),
    "set_property_failed": (
        "Setting MIoT {siid}.{piid} failed: {error}",
        "Ustawienie MIoT {siid}.{piid} nie powiodło się: {error}",
        "Le réglage MIoT {siid}.{piid} a échoué : {error}",
    ),
    "unsupported_model": (
        "This integration supports only model {model}",
        "Ta integracja obsługuje wyłącznie model {model}",
        "Cette intégration ne prend en charge que le modèle {model}",
    ),
    "cloud_no_data": (
        "Xiaomi Cloud returned no data",
        "Xiaomi Cloud nie zwróciło żadnych danych",
        "Le cloud Xiaomi n'a renvoyé aucune donnée",
    ),
    "log_cloud_back": (
        "%s: Xiaomi Cloud is responding again after %s failed requests",
        "%s: Xiaomi Cloud znowu odpowiada po %s nieudanych zapytaniach",
        "%s : le cloud Xiaomi répond de nouveau après %s requêtes en échec",
    ),
    "log_cloud_failed": (
        "%s: Xiaomi Cloud request failed (%s); retrying with backoff",
        "%s: zapytanie do Xiaomi Cloud nie powiodło się (%s); ponowienie "
        "z opóźnieniem",
        "%s : échec de la requête au cloud Xiaomi (%s) ; nouvel essai "
        "avec un délai croissant",
    ),
    "log_cloud_failed_again": (
        "%s: Xiaomi Cloud request failed again (%s), next attempt in %.0f s",
        "%s: zapytanie do Xiaomi Cloud znowu nie powiodło się (%s), "
        "kolejna próba za %.0f s",
        "%s : nouvel échec de la requête au cloud Xiaomi (%s), prochain "
        "essai dans %.0f s",
    ),
    "log_online_check_failed": (
        "%s: online check failed: %s",
        "%s: sprawdzenie połączenia nie powiodło się: %s",
        "%s : échec de la vérification de connexion : %s",
    ),
    "log_robot_online": (
        "%s: Xiaomi reports the robot online",
        "%s: Xiaomi zgłasza robota jako dostępnego",
        "%s : Xiaomi indique que le robot est en ligne",
    ),
    "log_robot_offline": (
        "%s: Xiaomi reports the robot offline",
        "%s: Xiaomi zgłasza robota jako niedostępnego",
        "%s : Xiaomi indique que le robot est hors ligne",
    ),
    "log_baseline_failed": (
        "%s: baseline read failed: %s",
        "%s: odczyt stanu początkowego nie powiódł się: %s",
        "%s : échec de la lecture de l'état initial : %s",
    ),
    "log_start_check_failed": (
        "%s: start check failed: %s",
        "%s: sprawdzenie startu nie powiodło się: %s",
        "%s : échec de la vérification du démarrage : %s",
    ),
    # Entities and services
    "unknown_option": (
        "Unknown option: {option}",
        "Nieznana opcja: {option}",
        "Option inconnue : {option}",
    ),
    "unknown_suction": (
        "Unknown suction level: {level}",
        "Nieznany poziom ssania: {level}",
        "Puissance d'aspiration inconnue : {level}",
    ),
    "unknown_command": (
        "Unknown X20 Max command: {command}",
        "Nieznane polecenie X20 Max: {command}",
        "Commande X20 Max inconnue : {command}",
    ),
    "unknown_entity": (
        "Unknown X20 Max entity: {entity_id}",
        "Nieznana encja X20 Max: {entity_id}",
        "Entité X20 Max inconnue : {entity_id}",
    ),
    "foreign_entity": (
        "{entity_id} does not belong to this integration",
        "{entity_id} nie należy do tej integracji",
        "{entity_id} n'appartient pas à cette intégration",
    ),
    "transport": (
        "Xiaomi Cloud OAuth (independent)",
        "Xiaomi Cloud OAuth (niezależny)",
        "Xiaomi Cloud OAuth (indépendant)",
    ),
    # Setup and migration
    "log_oauth_not_ready": (
        "X20 Max OAuth is not ready: %s",
        "OAuth X20 Max nie jest gotowe: %s",
        "L'OAuth du X20 Max n'est pas prêt : %s",
    ),
    "log_no_devices_migrating": (
        "No %s devices found while migrating %s",
        "Nie znaleziono urządzeń %s podczas migracji %s",
        "Aucun appareil %s trouvé pendant la migration de %s",
    ),
    "log_migration_no_match": (
        "Could not match legacy X20 Max entry %s to a cloud device",
        "Nie udało się dopasować starego wpisu X20 Max %s do urządzenia "
        "w chmurze",
        "Impossible d'associer l'ancienne entrée X20 Max %s à un appareil "
        "du cloud",
    ),
    "log_migrated": (
        "Migrated %s to standalone X20 Max transport",
        "Przeniesiono %s na niezależny transport X20 Max",
        "%s migré vers la connexion indépendante du X20 Max",
    ),
    "log_reauth_check_failed": (
        "Re-authentication check failed: %s",
        "Sprawdzenie ponownego uwierzytelnienia nie powiodło się: %s",
        "Échec de la vérification de la reconnexion : %s",
    ),
}


def text(language: str | None, key: str, **values: Any) -> str:
    """Return a technical message in the Home Assistant language.

    With no values the text is returned as is, so log lines keep their
    %-placeholders for the logger.
    """
    message = localize(language, *MESSAGES[key])
    return message.format(**values) if values else message
