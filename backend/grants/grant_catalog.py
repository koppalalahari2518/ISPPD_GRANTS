from datetime import date
from typing import Any, Dict, List


GRANT_DEADLINE = "1st July 2026"
CYCLE_YEAR = "2026-27"
COOLING_OFF_YEARS = 3
ISPPD_SECRETARY_EMAIL = "grants@isppd.org.in"
ISPPD_REPORT_EMAIL = "secretary@isppd.org.in"


PART1_FIELDS: List[Dict[str, Any]] = [
    {"name": "name", "label": "Name", "type": "text", "required": True},
    {"name": "age_gender", "label": "Age & Gender", "type": "text", "required": True},
    {"name": "affiliation", "label": "Affiliation", "type": "text", "required": True},
    {"name": "designation", "label": "Designation", "type": "text", "required": True},
    {"name": "city_state", "label": "City & State", "type": "text", "required": True},
    {"name": "pin_code", "label": "Pin code", "type": "text", "required": True},
    {"name": "telephone", "label": "Telephone", "type": "text", "required": False},
    {"name": "mobile_phone", "label": "Mobile phone", "type": "text", "required": True},
    {"name": "email", "label": "Email address", "type": "email", "required": True},
    {"name": "isppd_reg_no", "label": "ISPPD Registration no.", "type": "text", "required": True},
    {"name": "dci_reg_no_validity", "label": "DCI Registration No. with validity", "type": "text", "required": True},
    {"name": "home_address", "label": "Home Address", "type": "textarea", "required": True},
]


RESEARCH_PART3_FIELDS: List[Dict[str, Any]] = [
    {
        "name": "title_blind",
        "label": "1(a). Research Title (Do not include identity/place/department)",
        "type": "text",
        "required": True,
        "max_words": 50,
    },
    {
        "name": "summary",
        "label": "1(b). Research Summary",
        "type": "textarea",
        "required": True,
        "max_words": 250,
    },
    {
        "name": "problem_statement_rationale",
        "label": "2. Problem Statement and rationale of the study",
        "type": "textarea",
        "required": True,
        "max_words": 400,
    },
    {
        "name": "hypothesis_research_question",
        "label": "3. Hypothesis / Research question",
        "type": "textarea",
        "required": True,
        "max_words": 100,
    },
    {
        "name": "study_objectives",
        "label": "4. Study Objective(s)",
        "type": "textarea",
        "required": True,
        "max_words": 300,
    },
    {
        "name": "methodology",
        "label": (
            "5. Methodology (study design, study setting/area, sample size estimation and sampling strategy, "
            "inclusion/exclusion criteria, measurement tools, bias limitation measures, primary and secondary endpoints, "
            "data collection instruments, statistical analysis & ethical considerations)"
        ),
        "type": "textarea",
        "required": True,
        "max_words": 600,
    },
    {
        "name": "expected_outcomes_relevance",
        "label": "6. Expected outcomes & clinical relevance",
        "type": "textarea",
        "required": True,
        "max_words": 150,
    },
    {
        "name": "immediate_next_steps",
        "label": "7. Immediate next steps following the end of the project",
        "type": "textarea",
        "required": True,
        "max_words": 100,
    },
    {
        "name": "new_intellectual_property",
        "label": "8. Whether the study is going to generate new intellectual property",
        "type": "textarea",
        "required": True,
        "max_words": 100,
    },
    {
        "name": "references_vancouver",
        "label": "Reference (in Vancouver style)",
        "type": "textarea",
        "required": True,
    },
    {
        "name": "duration_months",
        "label": "Duration (in Months) — max 12 months from grant approval",
        "type": "number",
        "required": True,
        "min": 1,
        "max": 12,
    },
    {
        "name": "timeline_gantt_notes",
        "label": "Project timeline / Gantt chart description (or fill the Gantt table / upload chart below)",
        "type": "textarea",
        "required": False,
    },
    {
        "name": "tentative_start_date",
        "label": "9. Tentative date of start",
        "type": "date",
        "required": True,
    },
    {
        "name": "is_rct",
        "label": "Is this study a Randomized Controlled Trial (RCT)? (If Yes, CTRI proof is mandatory)",
        "type": "checkbox",
        "required": False,
    },
]


GRANT_CATALOG: Dict[str, Dict[str, Any]] = {
    "TRAVEL_LIFE": {
        "grant_type": "TRAVEL_LIFE",
        "title": "ISPPD Travel Grant Application – 2026-27",
        "short_label": "ISPPD Travel Grant Application (Life Members — Rs. 50,000)",
        "eligible_membership": "LIFE",
        "total_grants": 2,
        "amount_inr": 50000,
        "deadline": GRANT_DEADLINE,
        "eligibility_summary": (
            "Only For Life members of ISPPD — 02 grants of Rs. 50,000/- each. "
            "Previous recipients of any ISPPD grant may reapply only after a minimum interval of three (3) years "
            "from the date of receipt of their most recent ISPPD Grant."
        ),
        "cooling_off_notice": (
            "Previous recipients of any ISPPD grant may reapply only after a minimum interval of three (3) years "
            "from the date of receipt of their most recent ISPPD Grant"
        ),
        "terms_heading": "Terms and conditions of the travel grant:",
        "part3_warning": (
            "Part III Travel Information: Please do NOT disclose the identity of the applicant, place, or department "
            "in Part III. If disclosed, application will be rejected."
        ),
        "has_timeline_gantt": False,
        "has_copi_signature": False,
        "countersign_heading": "Countersign and Seal (HOD / Senior ISPPD Member)",
        "countersign_extra_fields": True,
        "part2_fields": [
            {"name": "purpose_of_proposed_travel", "label": "1. Purpose of proposed travel", "type": "textarea", "required": True},
            {"name": "supervisor_name", "label": "2. Name of the supervisor", "type": "text", "required": True},
            {"name": "event_name", "label": "3. Name of International Conference / Seminar / Symposium / Workshop / Training Program", "type": "text", "required": True},
            {"name": "organizers_details", "label": "3(a). Organizers Details", "type": "textarea", "required": True},
            {"name": "abstract_paper_title", "label": "3(b). Title of Abstract accepted / Paper", "type": "text", "required": True},
            {"name": "venue", "label": "4. Venue", "type": "text", "required": True},
            {"name": "venue_from_date", "label": "4(a). From date", "type": "date", "required": True},
            {"name": "venue_to_date", "label": "4(b). To date", "type": "date", "required": True},
            {
                "name": "purpose_of_visit",
                "label": "5. Purpose of visit",
                "type": "select",
                "options": ["Guest Speaker", "Keynote Speaker", "Any other"],
                "required": True,
            },
            {
                "name": "purpose_of_visit_other",
                "label": "5(a). If Any other, please specify (Character limit 300)",
                "type": "textarea",
                "required": False,
                "max_chars": 300,
                "conditional_on": {"field": "purpose_of_visit", "equals": "Any other"},
            },
            {
                "name": "other_funding_applied_or_receiving",
                "label": "6. Particulars if financial assistance applying for / receiving from other National sources / Organizers",
                "type": "textarea",
                "required": False,
            },
            {"name": "other_funding_agency_name", "label": "6(a). Name of the funding agency", "type": "text", "required": False},
            {"name": "previous_isppd_grants_details", "label": "6(b). Details of previous ISPPD grants", "type": "textarea", "required": False},
            {
                "name": "travel_mode",
                "label": "7. Travel Itinerary — Mode of Travel",
                "type": "select",
                "options": ["Road", "Train", "Air"],
                "required": True,
            },
            {"name": "departure_date", "label": "7(a). Departure Date", "type": "date", "required": True},
            {"name": "departure_from", "label": "7(b). Departure from", "type": "text", "required": True},
            {"name": "arrival_date", "label": "7(c). Arrival Date", "type": "date", "required": True},
            {"name": "arrival_at", "label": "7(d). Arrival at", "type": "text", "required": True},
        ],
        "part3_fields": [
            {
                "name": "aims_and_learning_outcomes",
                "label": "1. Aims of the proposed Travel & expected learning outcomes",
                "type": "textarea",
                "required": True,
                "max_words": 350,
            },
            {
                "name": "conference_activities_description",
                "label": "2. Detailed description of Conference / planned activities of your visit",
                "type": "textarea",
                "required": True,
                "max_words": 350,
            },
            {
                "name": "supervisor_hod_chairman_details",
                "label": (
                    "3. Name of the supervisor & Head of the Department / College or Organizing Chairman "
                    "of the planned visit with complete address (including email address & website details)"
                ),
                "type": "textarea",
                "required": True,
            },
            {
                "name": "relevance_to_isppd",
                "label": "4. Relevance to ISPPD",
                "type": "textarea",
                "required": True,
                "max_words": 200,
            },
        ],
        "attachments": [
            {"key": "cv_publications_5yr", "label": "1. Updated biodata / CV with publications in the last 5 years (PubMed, Scopus, WoS)", "required": True},
            {"key": "travel_assistance_3yr", "label": "2. Declaration / proof regarding travel assistance availed in the last 3 years", "required": True},
            {"key": "supervisor_support_letter", "label": "3. Letter of support from the proposed supervisor", "required": True},
            {"key": "invitation_letter", "label": "4. Letter of invitation from Head of Department / College or Organizing Chairman", "required": True},
            {"key": "dci_isppd_copy", "label": "5. Copy of DCI registration & ISPPD membership", "required": True},
            {"key": "isppd_events_3yr", "label": "6. Proof of ISPPD Conference / PG Convention attendance in the last 3 years", "required": True},
            {"key": "abstract_acceptance", "label": "7. Abstract acceptance of the Conference", "required": True},
            {"key": "abstract_copy", "label": "8. Copy of Abstract of Paper", "required": True},
            {"key": "other_agency_support", "label": "9. Declaration / proof regarding travel support sanctioned by any other agency", "required": True},
            {"key": "airfare_estimates", "label": "10. Total airfare estimates from authorized agencies (Economy class shortest route, if applicable)", "required": False},
            {"key": "conference_brochure", "label": "11. Brochure / Announcement of the Conference", "required": True},
            {"key": "registration_fee_receipt", "label": "12. Copy of Registration fee paid", "required": True},
        ],
        "terms_and_conditions": [
            "1. The applicant should be a life member of ISPPD for last 5 years & must have attended at least 3 national events of the society (national conference or PG convention)",
            "2. Pl submit the application in 2 separate folders; folder 1 should have full application duly signed with all enclosures while folder 2 should have ONLY part III of the application (part III points 1-4).",
            "3. Application without all enclosures will not be considered for the grant.",
            "4. The filled application must be countersigned by HOD (in case the member is a dental college faculty) or by senior member* of ISPPD (in case the member is HOD or a private practitioner)\nCountersigning senior member* should be senior to the applicant.",
        ],
        "release_note": (
            "A letter will be issued if your application is selected for the travel grant however money will be released "
            "after receipt of your report, which must be submitted to the HO immediately but not later than two months "
            "of your travel. Please send your application or report ONLY through mail at secretary@isppd.org.in"
        ),
        "declaration_text": (
            "I {name} certify that the information provided by me is correct to the best of my knowledge. "
            "If any of the above-mentioned information is found incorrect/ false, my application can be rejected. "
            "I also agree to abide by the terms and conditions for the grant."
        ),
    },
    "RESEARCH_LIFE": {
        "grant_type": "RESEARCH_LIFE",
        "title": "ISPPD Research Assistance Grant Application – 2026-27 (Life Members)",
        "short_label": "ISPPD Research Assistance Grant (Life Members — Rs. 25,000)",
        "eligible_membership": "LIFE",
        "total_grants": 10,
        "amount_inr": 25000,
        "deadline": GRANT_DEADLINE,
        "eligibility_summary": (
            "For Life members of ISPPD — Total 10 Grants – Rs. 25,000/- each. "
            "Previous recipients of any ISPPD grant may reapply only after a minimum interval of three (3) years "
            "from the date of receipt of their most recent ISPPD Grant."
        ),
        "cooling_off_notice": (
            "Previous recipients of any ISPPD grant may reapply only after a minimum interval of three (3) years "
            "from the date of receipt of their most recent ISPPD Grant"
        ),
        "terms_heading": "Terms and conditions of the grant:",
        "part3_warning": (
            "Part III Research Information: Please do NOT disclose the identity of researcher / place / department etc. in Part III. "
            "If disclosed, application will be rejected."
        ),
        "has_timeline_gantt": True,
        "has_copi_signature": True,
        "countersign_heading": "Countersign by the HOD / Head of the Institute / Senior Good Standing ISPPD Life Member",
        "countersign_extra_fields": False,
        "part2_fields": [
            {"name": "proposed_research_title", "label": "1. Title of the proposed research", "type": "text", "required": True},
            {"name": "co_investigators", "label": "2. Name of Co-investigator/s", "type": "textarea", "required": False},
            {"name": "research_place_1", "label": "3(i). Department / Place of proposed research", "type": "text", "required": True},
            {"name": "research_place_2", "label": "3(ii). Additional Department / Place (optional)", "type": "text", "required": False},
            {"name": "research_place_3", "label": "3(iii). Additional Department / Place (optional)", "type": "text", "required": False},
            {"name": "budget_consumable", "label": "4(a). Proposed Budget — Consumable (Rs.)", "type": "number", "required": True, "min": 0},
            {"name": "budget_non_consumable", "label": "4(b). Proposed Budget — Non-Consumable (Rs.)", "type": "number", "required": True, "min": 0},
            {"name": "budget_manpower", "label": "4(c). Proposed Budget — Manpower (Rs.)", "type": "number", "required": True, "min": 0},
        ],
        "part3_fields": RESEARCH_PART3_FIELDS,
        "attachments": [
            {"key": "short_cv_photo", "label": "1. Short C.V. with latest photo", "required": True},
            {"key": "ethical_clearance", "label": "2. Ethical clearance certificate", "required": True},
            {"key": "hod_or_senior_undertaking", "label": "3. Certificate undertaking by the HOD or senior good-standing ISPPD life member", "required": True},
            {"key": "dci_isppd_copy", "label": "4. Copy of updated DCI registration & ISPPD membership", "required": True},
            {"key": "ctri_proof", "label": "5. In case of RCT: proof of draft registration / final registered CTRI document (ICMR)", "required": False, "required_if_rct": True},
            {"key": "gantt_chart_file", "label": "6. Project timeline / Gantt chart upload (optional if filled in table)", "required": False},
        ],
        "terms_and_conditions": [
            "1. The study should be started after receiving the sanction letter from ISPPD Head Office and the duration of the study will be 1 year from the date of approval of grant.",
            "2. Research already completed at the time of receipt of letter or in progress will not be considered for the grant.",
            "3. A certificate to this effect must be signed by HOD of the department / Head of the Institute. However, in case of private practitioners’ self-attestation is required by the Principal Investigator and Co-investigator along with counter signed by Senior Good Standing ISPPD Life Member.",
            "4. The concept of the research project should be preferably be tried and tested. Previous work done in this area and publication (if any) must be enclosed with CV.",
            "5. Publication credits: If any publication arises out of this research, it is mandatory to write following declaration: “The research was conducted with grant/ partial grant received from Indian Society of Pedodontics and Preventive Dentistry as a part of their ‘ISPPD Research Assistance Grant scheme’ for its members”.",
            "6. Legal implication for Ethical conduct – The researcher getting the research grant will be responsible for not only obtaining ethical approval but also for ethical conduct of the trial and use of data as per the confidentiality principles of Code of Ethics, as defined by Indian Council for Medical Research and Govt. of India at the time of conduct of the research.",
            "7. Declaration that if they claim any other support/ grant for the same research then they should share the details of total budget, grant received from other funding agency and its terms etc.",
            "8. Any support from commercial organizations/ manufacturers etc. should be declared",
            "9. The filled application must be countersigned by HOD (in case the member is a dental college faculty) or by a senior member* of ISPPD (in case the member is HOD or a private practitioner)\nCountersigning senior member* should be senior to the applicant.",
            "10. Please submit the application in 2 separate folders; folder 1 should have full application duly signed with all enclosures while folder 2 should have ONLY part III of the application (points 1-9).",
        ],
        "release_note": (
            "A letter will be issued by Head office if your application is selected for the grant. "
            "However, money will be released after receipt of your report, which must be submitted to the HO "
            "immediately but not later than one month of completing the study. "
            "Please send your application or report ONLY through mail at secretary@isppd.org.in"
        ),
        "declaration_text": (
            "I {name} certify that the information provided by me is correct to the best of my knowledge. "
            "If any of the above-mentioned information is found incorrect/false, my application will be rejected. "
            "I also agree to abide by the terms and conditions of the grant."
        ),
    },
    "RESEARCH_STUDENT": {
        "grant_type": "RESEARCH_STUDENT",
        "title": "ISPPD Research Assistance Grant Application – 2026-27 (Student Members)",
        "short_label": "ISPPD Research Assistance Grant (Student Members — Rs. 10,000)",
        "eligible_membership": "STUDENT",
        "total_grants": 25,
        "amount_inr": 10000,
        "deadline": GRANT_DEADLINE,
        "eligibility_summary": (
            "For Student members of ISPPD — Total 25 Grants – Rs.10,000/- each. "
            "Previous recipients of any ISPPD grant may reapply only after a minimum interval of three (3) years "
            "from the date of receipt of their most recent ISPPD Grant."
        ),
        "cooling_off_notice": (
            "Previous recipients of any ISPPD grant may reapply only after a minimum interval of three (3) years "
            "from the date of receipt of their most recent ISPPD Grant"
        ),
        "terms_heading": "Terms and conditions of the grant:",
        "part3_warning": (
            "Part III Research Information: Please do NOT disclose the identity of researcher / place / department etc. in Part III. "
            "If disclosed, application will be rejected."
        ),
        "has_timeline_gantt": True,
        "has_copi_signature": False,
        "countersign_heading": "Countersign by the HOD / Head of the Institute",
        "countersign_extra_fields": False,
        "part2_fields": [
            {"name": "guide_name_designation", "label": "1. Name & designation of the Guide", "type": "text", "required": True},
            {"name": "coguide_name_designation", "label": "2. Name & designation of Co-Guide", "type": "text", "required": False},
            {"name": "research_place_1", "label": "3(i). Department / Place of proposed research", "type": "text", "required": True},
            {"name": "research_place_2", "label": "3(ii). Additional Department / Place (optional)", "type": "text", "required": False},
            {"name": "research_place_3", "label": "3(iii). Additional Department / Place (optional)", "type": "text", "required": False},
            {"name": "budget_consumable", "label": "4(a). Proposed Budget — Consumable (Rs.)", "type": "number", "required": True, "min": 0},
            {"name": "budget_non_consumable", "label": "4(b). Proposed Budget — Non-Consumable (Rs.)", "type": "number", "required": True, "min": 0},
            {"name": "budget_manpower", "label": "4(c). Proposed Budget — Manpower (Rs.)", "type": "number", "required": True, "min": 0},
        ],
        "part3_fields": RESEARCH_PART3_FIELDS,
        "attachments": [
            {"key": "short_cv_photo_both", "label": "1. Short CV with latest photo of both researcher & Guide", "required": True},
            {"key": "ethical_clearance", "label": "2. Ethical Clearance Certificate", "required": True},
            {"key": "hod_undertaking", "label": "3. Certificate Undertaking by the HOD", "required": True},
            {"key": "dci_isppd_copy", "label": "4. Copy of updated DCI registration & ISPPD membership", "required": True},
            {"key": "ctri_proof", "label": "5. In case of RCT: proof of draft registration / final registered CTRI document (ICMR)", "required": False, "required_if_rct": True},
            {"key": "gantt_chart_file", "label": "6. Project timeline / Gantt chart upload (optional if filled in table)", "required": False},
        ],
        "terms_and_conditions": [
            "1. Eligibility: Only 1st and 2nd year post graduate students can apply for this research grant.",
            "2. The study should be started after receiving the sanction letter from ISPPD Head Office and the duration of the study will be 1 year from the date of approval of grant.",
            "3. Research already completed at the time of receipt of letter or in progress would not be considered for the grant.",
            "4. A certificate to this effect must be signed by HOD of the department / Head of the institute.",
            "5. The concept of the research project should be preferably be tried and tested. Previous work done in this area and publication (if any) must be enclosed with CV.",
            "6. Publication credits: If any publication arises out of this research, it is mandatory to write following declaration: “The research was conducted with grant/ partial grant received from Indian Society of Pedodontics and Preventive Dentistry as a part of their ‘ISPPD Research Assistance Grant scheme’ for its student members.”",
            "7. Legal implication for Ethical conduct – The researcher getting the research grant will be responsible for not only obtaining ethical approval but also for ethical conduct of the trial and use of data as per the confidentiality principles of Code of Ethics, as defined by Indian Council for Medical Research and Govt. of India at the time of conduct of the research.",
            "8. Declaration that if they claim any other support/ grant for the same research then they should share the details of total budget, grant received from other funding agency and its terms etc.",
            "9. Any support from commercial organizations/ manufacturers etc. should be declared",
            "10. The filled application must be countersigned by the HOD of the department / Head of the institute.",
            "11. Please submit the application in 2 separate folders; folder 1 should have full application duly signed with all enclosures while folder 2 should have ONLY part III of the application (points 1-9).",
        ],
        "release_note": (
            "A letter will be issued by Head office if your application is selected for the grant. "
            "However, money will be released after receipt of your report, which must be submitted to the HO "
            "immediately but not later than one month of completing the study. "
            "Please send your application or report ONLY through mail at secretary@isppd.org.in"
        ),
        "declaration_text": (
            "I {name} certify that the information provided by me is correct to the best of my knowledge. "
            "If any of the above-mentioned information is found incorrect/ false, my application will be rejected. "
            "I also agree to abide by the terms and conditions of the grant."
        ),
    },
}


def get_eligible_grants_for_member(member: Any, reference_date: date | None = None) -> List[Dict[str, Any]]:
    """
    Filter the 3 grant types by the logged-in member's membership_type (LIFE vs STUDENT)
    and compute detailed eligibility flags (3-year cooling off, 5-year Life membership, PG year 1-2).
    """
    today = reference_date or date.today()
    membership_type = (member.membership_type or "").upper()

    cooling_off_blocked = False
    cooling_off_reason = None
    if member.last_grant_received_date:
        days_since = (today - member.last_grant_received_date).days
        if days_since < COOLING_OFF_YEARS * 365:
            cooling_off_blocked = True
            cooling_off_reason = (
                f"Previous ISPPD grant received on {member.last_grant_received_date.isoformat()}. "
                f"Minimum {COOLING_OFF_YEARS}-year interval required before reapplying."
            )

    options: List[Dict[str, Any]] = []
    for grant_key, spec in GRANT_CATALOG.items():
        if spec["eligible_membership"] != membership_type:
            continue

        reasons: List[str] = []
        if cooling_off_blocked and cooling_off_reason:
            reasons.append(cooling_off_reason)

        if grant_key == "TRAVEL_LIFE":
            if member.membership_start_date:
                years_member = (today - member.membership_start_date).days / 365.25
                if years_member < 5:
                    reasons.append(
                        f"Travel Grant requires 5+ years of ISPPD Life Membership (currently ~{years_member:.1f} years)."
                    )
            if (member.national_events_attended or 0) < 3:
                reasons.append(
                    f"Travel Grant requires attendance at least 3 national ISPPD events (recorded: {member.national_events_attended or 0})."
                )

        if grant_key == "RESEARCH_STUDENT":
            if member.pg_year not in (1, 2):
                reasons.append(
                    f"Only 1st and 2nd year postgraduate students can apply (profile shows year: {member.pg_year or 'unspecified'})."
                )

        options.append(
            {
                **spec,
                "is_eligible": len(reasons) == 0,
                "ineligibility_reasons": reasons,
            }
        )

    return options
