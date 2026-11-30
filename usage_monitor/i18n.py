"""Interface language: Spanish source strings, English translations.

Strings are written in Spanish in the code and wrapped in ``_()``. When the interface language
is English, ``_()`` returns the translation from ``EN``; any text without a translation falls
back to Spanish, so a missing entry never breaks the widget.

The language is chosen, in this order, by the ``USO_LIMITES_LANG`` environment variable
(``es`` or ``en``), the ``language`` preference set from the widget menu, and the Windows
display language. Anything that is not Spanish uses English.
"""

import ctypes
import locale
import os


SUPPORTED = ("en", "es")
ENV_VAR = "USO_LIMITES_LANG"

_current = None


EN = {
    # Window, menu and widget
    "Uso y límites": "Usage & Limits",
    "Avisos": "Alerts",
    "Animaciones": "Animations",
    "Probar animaciones": "Try animations",
    "Cristal": "Glass",
    "Actualizar": "Refresh",
    "Cerrar": "Close",
    "Idioma": "Language",
    "Iniciar con Windows": "Start with Windows",
    "Reinicio de {name}": "{name} reset",
    "Reinicio semanal": "Weekly reset",
    "Sesión": "Session",
    "Semana": "Week",
    "Actualizando…": "Updating…",
    "En pausa: sin actividad": "Paused: no activity",
    "Sin datos todavía.": "No data yet.",
    "Error interno. Reinicia la app.": "Internal error. Restart the app.",
    "No se pudo iniciar la aplicación. Ejecuta python -m usage_monitor desde la carpeta del proyecto para diagnosticar el error.":
        "The app could not start. Run python -m usage_monitor from the project folder to see the error.",
    # Times and resets
    "pendiente": "pending",
    "en {days} d {hours} h": "in {days} d {hours} h",
    "en {hours} h {minutes} min": "in {hours} h {minutes} min",
    "en {minutes} min": "in {minutes} min",
    "Reinicio no informado": "Reset time not reported",
    "Reinicia {time}": "Resets {time}",
    "hace {n} s": "{n} s ago",
    "hace {n} min": "{n} min ago",
    "hace {n} h": "{n} h ago",
    "{days} días": "{days} days",
    "{hours} horas": "{hours} hours",
    "{minutes} minutos": "{minutes} minutes",
    "Ventana principal": "Primary window",
    "Ventana secundaria": "Secondary window",
    # Notifications
    "{name} al {n} %": "{name} at {n}%",
    "{name} al 90 %": "{name} at 90%",
    "Se restablece a las {time}.": "Resets at {time}.",
    "Umbral de avisos": "Alert threshold",
    # Claude Code
    "No se encuentra Claude Code. Instálalo e inicia sesión con tu cuenta.":
        "Claude Code not found. Install it and sign in with your account.",
    "Claude Code no ha entregado límites del plan.": "Claude Code did not report plan limits.",
    "La consulta se ha cancelado.": "The request was cancelled.",
    "No se ha podido iniciar Claude Code.": "Could not start Claude Code.",
    "Claude Code necesita una sesión válida. Ejecuta claude e inicia sesión.":
        "Claude Code needs a valid session. Run claude and sign in.",
    "Claude Code no ha devuelto límites. Se reintentará más tarde.":
        "Claude Code returned no limits. Will retry later.",
    "Claude ha entregado un formato no válido.": "Claude returned an invalid format.",
    "Claude todavía no ha entregado límites; completa una respuesta en la sesión conectada.":
        "Claude has not reported limits yet; finish one reply in the connected session.",
    "Claude ha entregado límites no válidos.": "Claude returned invalid limits.",
    "Claude ha entregado una ventana no válida.": "Claude returned an invalid window.",
    "Claude todavía no ha entregado porcentajes de suscripción.":
        "Claude has not reported subscription percentages yet.",
    # Codex CLI
    "No se encuentra Codex CLI. Instálalo e inicia sesión con tu cuenta.":
        "Codex CLI not found. Install it and sign in with your account.",
    "Codex necesita una sesión válida. Ejecuta codex login.": "Codex needs a valid session. Run codex login.",
    "La cuenta o su política no permite esta consulta.": "Your account or its policy does not allow this request.",
    "Codex ha limitado las consultas. Se reintentará más tarde.": "Codex is rate limiting requests. Will retry later.",
    "No se pudo consultar Codex. Revisa la conexión y la sesión de Codex CLI.":
        "Could not query Codex. Check your connection and your Codex CLI session.",
    "No se ha podido iniciar Codex CLI.": "Could not start Codex CLI.",
    "Codex ha cerrado la conexión.": "Codex closed the connection.",
    "Codex ha devuelto una respuesta incompatible.": "Codex returned an incompatible response.",
    "Codex terminó antes de entregar el consumo.": "Codex exited before reporting usage.",
    "Codex ha devuelto una respuesta incompleta.": "Codex returned an incomplete response.",
    "Codex no ha respondido a tiempo. Se reintentará automáticamente.":
        "Codex did not respond in time. Will retry automatically.",
    "Codex ha devuelto una respuesta no válida.": "Codex returned an invalid response.",
    "Esta cuenta no ha entregado métricas de límites.": "This account did not report limit metrics.",
    "Codex ha devuelto un grupo de límites no válido.": "Codex returned an invalid limit group.",
    "Codex ha devuelto un nombre de límite no válido.": "Codex returned an invalid limit name.",
    "Codex ha devuelto una ventana no válida.": "Codex returned an invalid window.",
    "Créditos: sin límite informado por el servicio": "Credits: no limit reported by the service",
    "Saldo de créditos no válido.": "Invalid credit balance.",
    "Saldo informado: {balance} créditos": "Reported balance: {balance} credits",
    "Codex ha entregado más ventanas de las admitidas.": "Codex returned more windows than supported.",
    "Esta cuenta no ha entregado porcentajes ni saldo de créditos.":
        "This account reported neither percentages nor a credit balance.",
    "Sin porcentajes disponibles para esta cuenta": "No percentages available for this account",
    "Plan informado: {plan}": "Reported plan: {plan}",
    # Validation and local files
    "Dato no válido: {name}.": "Invalid value: {name}.",
    "Dato fuera de rango: {name}.": "Value out of range: {name}.",
    "El archivo local supera el tamaño permitido.": "The local file is larger than allowed.",
    "No se pudo leer el archivo de datos local.": "Could not read the local data file.",
    "El archivo local tiene un formato no válido.": "The local file has an invalid format.",
    "No se pudieron guardar los datos locales.": "Could not save local data.",
    "Los datos locales de consumo tienen un formato no válido.": "The local usage data has an invalid format.",
    # Command line
    "Monitor local de consumo de Codex y Claude": "Local usage monitor for Codex and Claude",
    "Consultar únicamente las métricas de Codex": "Query only the Codex metrics",
    "Servicios visibles: claude, codex o claude,codex": "Visible services: claude, codex or claude,codex",
    "usa claude, codex o claude,codex": "use claude, codex or claude,codex",
}

# Short weekday names, Monday first.
DAYS = {
    "es": ("lun", "mar", "mié", "jue", "vie", "sáb", "dom"),
    "en": ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"),
}


def _windows_language():
    try:
        lang_id = ctypes.windll.kernel32.GetUserDefaultUILanguage()
    except (AttributeError, OSError):
        return None
    # The primary language is the low 10 bits; 0x0A is Spanish.
    return "es" if lang_id & 0x3FF == 0x0A else "en"


def _locale_language():
    try:
        name = locale.getlocale()[0] or os.environ.get("LANG", "")
    except ValueError:
        name = os.environ.get("LANG", "")
    return "es" if name.lower().startswith(("es", "spanish")) else "en"


def detect(preference=None):
    """Pick the interface language from the environment, the saved preference or the system."""
    forced = os.environ.get(ENV_VAR, "").strip().lower()
    if forced in SUPPORTED:
        return forced
    if preference in SUPPORTED:
        return preference
    return (_windows_language() if os.name == "nt" else None) or _locale_language()


def set_language(language):
    global _current
    _current = language if language in SUPPORTED else detect()


def language():
    if _current is None:
        set_language(detect())
    return _current


def _(text, **values):
    """Translate a Spanish source string and fill its ``{placeholders}``."""
    if language() == "en":
        text = EN.get(text, text)
    return text.format(**values) if values else text


def weekday(index):
    return DAYS[language()][index]


_UNITS = {"días": "{days} días", "horas": "{hours} horas", "minutos": "{minutes} minutos"}
_UNIT_KEYS = {"días": "days", "horas": "hours", "minutos": "minutes"}


def display_label(label):
    """Translate a stored window label such as ``5 horas`` or ``bucket · 7 días`` for display.

    Labels are kept in Spanish in the saved data because other modules use them as
    identifiers; only what is drawn on screen is translated.
    """
    *prefix, last = label.rsplit(" · ", 1)
    amount, _sep, unit = last.partition(" ")
    if unit in _UNITS and amount.replace(".", "", 1).isdigit():
        last = _(_UNITS[unit], **{_UNIT_KEYS[unit]: amount})
    else:
        last = _(last)
    return " · ".join([*prefix, last])
