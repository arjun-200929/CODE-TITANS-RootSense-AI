from gemini_diagnosis import analyze_with_gemini


def safe_ai_analysis(investigation, preliminary):

    try:
        report = analyze_with_gemini(
            investigation,
            preliminary
        )

        if not report or not report.strip():
            return {
                "status": "EMPTY_RESPONSE",
                "report": None,
                "error": "Gemini returned an empty response"
            }

        return {
            "status": "SUCCESS",
            "report": report,
            "error": None
        }

    except Exception as error:

        return {
            "status": "FAILED",
            "report": None,
            "error": type(error).__name__
        }