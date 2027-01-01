from applications_tracker.enums import ApplicationStatus

STATUS_TRANSITIONS = {
    ApplicationStatus.SAVED: {ApplicationStatus.APPLIED, ApplicationStatus.INTERVIEW},
    ApplicationStatus.APPLIED: {ApplicationStatus.INTERVIEW, ApplicationStatus.REJECTED},
    ApplicationStatus.INTERVIEW: {ApplicationStatus.ACCEPTED, ApplicationStatus.REJECTED},
}

FINAL_STATUSES = {ApplicationStatus.ACCEPTED, ApplicationStatus.REJECTED}


def validate_status_transitions(
    current_status: ApplicationStatus, next_status: ApplicationStatus
) -> bool:
    allowed_statuses = STATUS_TRANSITIONS.get(current_status, set())
    return next_status in allowed_statuses 
