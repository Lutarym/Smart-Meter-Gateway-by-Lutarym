# Integrationsversion: 2.10.0
"""Sichtbare Texte, die direkt aus dem Code kommen, in vier Sprachen.

Schlüssel ist jeweils der deutsche Text. Maßgeblich ist die in Home Assistant
eingestellte Systemsprache. Für andere Sprachen wird Englisch verwendet, für
fehlende Einträge der deutsche Text.
"""

from __future__ import annotations

from typing import Any

from homeassistant.core import HomeAssistant

LANGUAGES = ("de", "en", "fr", "ja")

# deutscher Text -> (Englisch, Französisch, Japanisch)
_TEXTS: dict[str, tuple[str, str, str]] = {
    # Formularfelder
    "CSV Datei für 1.8.0 (Netzbezug, Energie bezogen)": (
        "CSV file for 1.8.0 (grid draw, 'Energie bezogen')",
        "Fichier CSV pour 1.8.0 (soutirage, « Energie bezogen »)",
        "1.8.0のCSVファイル(買電、「Energie bezogen」)",
    ),
    "Startwert 1.8.0 in kWh (nur Fallback, optional)": (
        "Start value 1.8.0 in kWh (fallback only, optional)",
        "Valeur de départ 1.8.0 en kWh (secours uniquement, facultatif)",
        "開始値 1.8.0 (kWh、予備のみ、任意)",
    ),
    "CSV Datei für 2.8.0 (Einspeisung, Energie geliefert)": (
        "CSV file for 2.8.0 (feed-in, 'Energie geliefert')",
        "Fichier CSV pour 2.8.0 (injection, « Energie geliefert »)",
        "2.8.0のCSVファイル(売電、「Energie geliefert」)",
    ),
    "Startwert 2.8.0 in kWh (nur Fallback, optional)": (
        "Start value 2.8.0 in kWh (fallback only, optional)",
        "Valeur de départ 2.8.0 en kWh (secours uniquement, facultatif)",
        "開始値 2.8.0 (kWh、予備のみ、任意)",
    ),
    "alle 5 Minuten": ("every 5 minutes", "toutes les 5 minutes", "5分ごと"),
    "alle 15 Minuten": ("every 15 minutes", "toutes les 15 minutes", "15分ごと"),
    "alle 30 Minuten": ("every 30 minutes", "toutes les 30 minutes", "30分ごと"),
    "jede Stunde": ("every hour", "toutes les heures", "1時間ごと"),
    "alle 12 Stunden": ("every 12 hours", "toutes les 12 heures", "12時間ごと"),
    "alle 24 Stunden (empfohlen)": (
        "every 24 hours (recommended)",
        "toutes les 24 heures (recommandé)",
        "24時間ごと(推奨)",
    ),
    "alle {minutes} Minuten (bisheriger Wert)": (
        "every {minutes} minutes (current value)",
        "toutes les {minutes} minutes (valeur actuelle)",
        "{minutes}分ごと(現在の値)",
    ),
    "Gateway einmal pro Woche automatisch neu starten": (
        "Restart the gateway automatically once a week",
        "Redémarrer automatiquement la passerelle une fois par semaine",
        "ゲートウェイを週1回自動的に再起動",
    ),
    "Wochentag für den wöchentlichen Neustart": (
        "Weekday for the weekly restart",
        "Jour du redémarrage hebdomadaire",
        "毎週の再起動の曜日",
    ),
    "Uhrzeit für den wöchentlichen Neustart": (
        "Time for the weekly restart",
        "Heure du redémarrage hebdomadaire",
        "毎週の再起動の時刻",
    ),
    "Montag": ("Monday", "Lundi", "月曜日"),
    "Dienstag": ("Tuesday", "Mardi", "火曜日"),
    "Mittwoch": ("Wednesday", "Mercredi", "水曜日"),
    "Donnerstag": ("Thursday", "Jeudi", "木曜日"),
    "Freitag": ("Friday", "Vendredi", "金曜日"),
    "Samstag": ("Saturday", "Samedi", "土曜日"),
    "Sonntag": ("Sunday", "Dimanche", "日曜日"),
    "Abrufintervall. Empfehlung: alle 24 Stunden, denn bei zu vielen "
    "Abfragen kann die HAN Schnittstelle sperren": (
        "Polling interval. Recommended: every 24 hours, because too many "
        "requests can lock the HAN interface",
        "Intervalle d'interrogation. Recommandé : toutes les 24 heures, car "
        "trop de requêtes peuvent bloquer l'interface HAN",
        "取得間隔。推奨は24時間ごとです。取得が多すぎるとHANインターフェースが"
        "ロックされることがあります",
    ),
    "Nein, vorhandene Werte nur überschreiben": (
        "No, only overwrite existing values",
        "Non, seulement écraser les valeurs existantes",
        "いいえ、既存の値を上書きするだけにする",
    ),
    "Ja, ALLE vorhandenen Werte dieses Sensors vorher löschen (nicht rückgängig zu machen)": (
        "Yes, delete ALL existing values of this sensor first (cannot be undone)",
        "Oui, supprimer d'abord TOUTES les valeurs existantes de ce capteur (irréversible)",
        "はい、このセンサーの既存の値を先に「すべて」削除する(元に戻せません)",
    ),
    "Historie importieren für 1.8.0 (Netzbezug)": (
        "Import history for 1.8.0 (grid draw)",
        "Importer l'historique pour 1.8.0 (soutirage)",
        "1.8.0(買電)の履歴をインポート",
    ),
    "Historie importieren für 2.8.0 (Einspeisung)": (
        "Import history for 2.8.0 (feed-in)",
        "Importer l'historique pour 2.8.0 (injection)",
        "2.8.0(売電)の履歴をインポート",
    ),
    "1.8.0 (Netzbezug)": ("1.8.0 (grid draw)", "1.8.0 (soutirage)", "1.8.0(買電)"),
    "2.8.0 (Einspeisung)": ("2.8.0 (feed-in)", "2.8.0 (injection)", "2.8.0(売電)"),
    # Entitätsnamen
    "Gateway neu starten": (
        "Restart gateway",
        "Redémarrer la passerelle",
        "ゲートウェイを再起動",
    ),
    "Integrations-Version": (
        "Integration version",
        "Version de l'intégration",
        "統合バージョン",
    ),
    "IP-Adresse": ("IP address", "Adresse IP", "IPアドレス"),
    "Benutzername": ("Username", "Nom d'utilisateur", "ユーザー名"),
    "1.8.0 Aktiv": ("1.8.0 active", "1.8.0 actif", "1.8.0 有効"),
    "2.8.0 Aktiv": ("2.8.0 active", "2.8.0 actif", "2.8.0 有効"),
    "Zugang gültig ab": ("Access valid from", "Accès valable à partir du", "アクセス有効開始日"),
    "Bezug": ("Grid draw", "Soutirage", "買電"),
    "Einspeisung": ("Feed-in", "Injection", "売電"),
    "Verbrauch": ("Consumption", "Consommation", "消費"),
    "Erzeugung": ("Generation", "Production", "発電"),
    "15-Min": ("15 min", "15 min", "15分"),
    "Monat": ("Month", "Mois", "月"),
    "Tag": ("Day", "Jour", "日"),
    "Jahr": ("Year", "Année", "年"),
    "Woche": ("Week", "Semaine", "週"),
    "Zähler-ID": ("Meter ID", "ID du compteur", "メーターID"),
    "Name": ("Name", "Nom", "名前"),
    "Beschreibung": ("Description", "Description", "説明"),
    "Kommunikationstyp": ("Communication type", "Type de communication", "通信タイプ"),
    "Protokoll-Typ": ("Protocol type", "Type de protocole", "プロトコルタイプ"),
    "Protokoll-Version": ("Protocol version", "Version du protocole", "プロトコルバージョン"),
    "Ausleseintervall": ("Reading interval", "Intervalle de relevé", "読み取り間隔"),
    "Abfrageversuche": ("Polling attempts", "Tentatives d'interrogation", "取得試行回数"),
    "Zähleradresse": ("Meter address", "Adresse du compteur", "メーターアドレス"),
    "Medium": ("Medium", "Fluide", "媒体"),
    "Zeitstempel": ("Timestamp", "Horodatage", "タイムスタンプ"),
    "Ist valide": ("Is valid", "Est valide", "有効"),
    "Signiert (eichrechtskonformer Ablesewert)": (
        "Signed (reading compliant with calibration law)",
        "Signé (relevé conforme à la métrologie légale)",
        "署名済み(計量法準拠の指示値)",
    ),
    "Profil-ID": ("Profile ID", "ID du profil", "プロファイルID"),
    "TAF-Typ": ("TAF type", "Type TAF", "TAFタイプ"),
    "Messgröße": ("Measured quantity", "Grandeur mesurée", "測定量"),
    "Registerperiode": ("Register period", "Période de registre", "レジスタ期間"),
    "Abrechnungsperiode": ("Billing period", "Période de facturation", "請求期間"),
    "Vorhaltezeit": ("Retention period", "Durée de conservation", "保持期間"),
    "Beginn Gültigkeit": ("Valid from", "Début de validité", "有効期間の開始"),
    "Ende Gültigkeit": ("Valid until", "Fin de validité", "有効期間の終了"),
    "Abgelaufen": ("Expired", "Expiré", "期限切れ"),
    "Zählpunkt": ("Metering point", "Point de comptage", "計量点"),
    "Tarifstufen": ("Tariff levels", "Niveaux tarifaires", "料金段階"),
    "Tag Beginn": ("Start of day", "Début de journée", "日の開始"),
    "PPC-Firmware unbekannt": (
        "PPC firmware unknown",
        "Firmware PPC inconnu",
        "PPCファームウェア不明",
    ),
    "unbekannt": ("unknown", "inconnu", "不明"),
    # Meldungen
    "Gateway-Neustart fehlgeschlagen: {err}": (
        "Gateway restart failed: {err}",
        "Échec du redémarrage de la passerelle : {err}",
        "ゲートウェイの再起動に失敗しました: {err}",
    ),
    "PPC SMGW Historien-Import {obis}": (
        "PPC SMGW history import {obis}",
        "PPC SMGW import de l'historique {obis}",
        "PPC SMGW 履歴インポート {obis}",
    ),
    "Historien-Import konnte nicht durchgeführt werden: keine Entity für OBIS {obis} gefunden.": (
        "The history import could not be carried out: no entity found for OBIS {obis}.",
        "L'import de l'historique n'a pas pu être effectué : aucune entité trouvée pour OBIS {obis}.",
        "履歴インポートを実行できませんでした: OBIS {obis}のエンティティが見つかりません。",
    ),
    " (rückwärts gerechnet ab Live-Anker {anchor} kWh auf der letzten CSV-Zeile)": (
        " (calculated backwards from the live anchor {anchor} kWh on the last CSV row)",
        " (calculé à rebours depuis la valeur en direct {anchor} kWh sur la dernière ligne du CSV)",
        "(CSV最終行のライブ値{anchor} kWhから逆算)",
    ),
    " (⚠️ Brücke NICHT geschrieben: {reason})": (
        " (⚠️ gap up to now NOT written: {reason})",
        " (⚠️ raccord jusqu'à maintenant NON écrit : {reason})",
        "(⚠️ 現在までの補完は書き込まれていません: {reason})",
    ),
    " (+ {hours} Std. bis jetzt überbrückt)": (
        " (+ {hours} h bridged up to now)",
        " (+ {hours} h comblées jusqu'à maintenant)",
        "(+ 現在までの{hours}時間を補完)",
    ),
    " (Vorwärts-Modus, kein Live-Anker verfügbar)": (
        " (forward mode, no live anchor available)",
        " (mode progressif, aucune valeur en direct disponible)",
        "(順方向モード、ライブ値なし)",
    ),
    "Vorhandene Statistik wurde vorher gelöscht.": (
        "Existing statistics were deleted first.",
        "Les statistiques existantes ont été supprimées au préalable.",
        "既存の統計は事前に削除されました。",
    ),
    "Vorhandene Statistik wurde nicht gelöscht.": (
        "Existing statistics were not deleted.",
        "Les statistiques existantes n'ont pas été supprimées.",
        "既存の統計は削除されていません。",
    ),
    "1:1-CSV-Import für {entity} abgeschlossen ({path}).\n\n"
    "Zeitraum: {first} bis {last}{note}\n"
    "Start: {start} kWh\n"
    "Ende: {end} kWh\n"
    "{points} Stundenwerte geschrieben.\n"
    "{cleared} {rebased} Live-Stunden nach dem CSV-Ende wurden auf die neue Kette angepasst.\n\n"
    "Monatsaufteilung: {breakdown}": (
        "1:1 CSV import for {entity} finished ({path}).\n\n"
        "Period: {first} to {last}{note}\n"
        "Start: {start} kWh\n"
        "End: {end} kWh\n"
        "{points} hourly values written.\n"
        "{cleared} {rebased} live hours after the end of the CSV were adjusted to the new series.\n\n"
        "Monthly breakdown: {breakdown}",
        "Import CSV 1:1 pour {entity} terminé ({path}).\n\n"
        "Période : {first} à {last}{note}\n"
        "Début : {start} kWh\n"
        "Fin : {end} kWh\n"
        "{points} valeurs horaires écrites.\n"
        "{cleared} {rebased} heures en direct après la fin du CSV ont été adaptées à la nouvelle série.\n\n"
        "Répartition mensuelle : {breakdown}",
        "{entity}の1:1 CSVインポートが完了しました({path})。\n\n"
        "期間: {first} ～ {last}{note}\n"
        "開始: {start} kWh\n"
        "終了: {end} kWh\n"
        "1時間値を{points}件書き込みました。\n"
        "{cleared} CSV終了後のライブ値{rebased}時間分を新しい系列に合わせて調整しました。\n\n"
        "月別内訳: {breakdown}",
    ),
    "Historien-Import für {entity} abgeschlossen.\n\n"
    "Start: {start} kWh am {date}\n"
    "Ende: {end} kWh (Ziel: {target} kWh)\n"
    "{points} Stundenwerte geschrieben.\n\n"
    "Monatsaufteilung: {breakdown}": (
        "History import for {entity} finished.\n\n"
        "Start: {start} kWh on {date}\n"
        "End: {end} kWh (target: {target} kWh)\n"
        "{points} hourly values written.\n\n"
        "Monthly breakdown: {breakdown}",
        "Import de l'historique pour {entity} terminé.\n\n"
        "Début : {start} kWh le {date}\n"
        "Fin : {end} kWh (cible : {target} kWh)\n"
        "{points} valeurs horaires écrites.\n\n"
        "Répartition mensuelle : {breakdown}",
        "{entity}の履歴インポートが完了しました。\n\n"
        "開始: {start} kWh({date})\n"
        "終了: {end} kWh(目標: {target} kWh)\n"
        "1時間値を{points}件書き込みました。\n\n"
        "月別内訳: {breakdown}",
    ),
    "Historien-Import fehlgeschlagen: {err}": (
        "History import failed: {err}",
        "Échec de l'import de l'historique : {err}",
        "履歴インポートに失敗しました: {err}",
    ),
    "Historien-Import mit einem unerwarteten Fehler abgebrochen - siehe Protokoll für Details.": (
        "History import stopped by an unexpected error. See the log for details.",
        "Import de l'historique interrompu par une erreur inattendue. Consultez le journal pour plus de détails.",
        "予期しないエラーにより履歴インポートを中断しました。詳細はログを確認してください。",
    ),
    "Keine Entity mit OBIS {obis} gefunden - bitte 'target_entity' im Service-Aufruf explizit angeben.": (
        "No entity with OBIS {obis} found. Please specify 'target_entity' explicitly in the action call.",
        "Aucune entité avec OBIS {obis} trouvée. Veuillez indiquer explicitement 'target_entity' dans l'appel de l'action.",
        "OBIS {obis}のエンティティが見つかりません。アクションの呼び出しで'target_entity'を明示的に指定してください。",
    ),
    "Mehrere Entities mit OBIS {obis} gefunden ({matches}) - bitte 'target_entity' im Service-Aufruf explizit angeben.": (
        "Several entities with OBIS {obis} found ({matches}). Please specify 'target_entity' explicitly in the action call.",
        "Plusieurs entités avec OBIS {obis} trouvées ({matches}). Veuillez indiquer explicitement 'target_entity' dans l'appel de l'action.",
        "OBIS {obis}のエンティティが複数見つかりました({matches})。アクションの呼び出しで'target_entity'を明示的に指定してください。",
    ),
    "Entweder 'csv_path' (1:1-Import) ODER 'start_date' zusammen mit 'source_entity' (skalierter Import) müssen angegeben werden.": (
        "Either 'csv_path' (1:1 import) OR 'start_date' together with 'source_entity' (scaled import) must be specified.",
        "Il faut indiquer soit 'csv_path' (import 1:1), SOIT 'start_date' avec 'source_entity' (import mis à l'échelle).",
        "'csv_path'(1:1インポート)、または'start_date'と'source_entity'(スケーリングインポート)のいずれかを指定する必要があります。",
    ),
    "Ziel-Entity '{entity}' hat aktuell keinen gültigen Zustand - Import abgebrochen.": (
        "Target entity '{entity}' currently has no valid state. Import cancelled.",
        "L'entité cible '{entity}' n'a actuellement aucun état valide. Import annulé.",
        "ターゲットエンティティ'{entity}'の状態が現在有効ではありません。インポートを中止しました。",
    ),
    "Zustand von '{entity}' ('{state}') ist keine Zahl.": (
        "The state of '{entity}' ('{state}') is not a number.",
        "L'état de '{entity}' ('{state}') n'est pas un nombre.",
        "'{entity}'の状態('{state}')は数値ではありません。",
    ),
}


def language(hass: HomeAssistant | None) -> str:
    """Systemsprache als Kürzel, auf die vier vorhandenen Sprachen begrenzt."""
    raw = getattr(getattr(hass, "config", None), "language", None) or "de"
    short = str(raw).replace("_", "-").split("-")[0].lower()
    return short if short in LANGUAGES else "en"


def tr(hass: HomeAssistant | None, text: str, **values: Any) -> str:
    """Übersetzt einen deutschen Text und setzt die Platzhalter ein."""
    lang = language(hass)
    if lang != "de" and text in _TEXTS:
        text = _TEXTS[text][LANGUAGES.index(lang) - 1]
    return text.format(**values) if values else text


def variants(text: str) -> tuple[str, ...]:
    """Alle Sprachfassungen eines Textes, der deutsche zuerst."""
    return (text, *_TEXTS.get(text, ()))
