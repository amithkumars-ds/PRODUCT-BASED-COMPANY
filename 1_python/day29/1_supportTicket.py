class SupportTicket:
    def __init__(self,
                 ticket_id,
                 issue_description,
                 customer_name,
                 priority="medium",
                 status="open"
                 ):
        self.ticket_id = ticket_id
        self.issue_description = issue_description
        self.customer_name = customer_name
        self.priority = priority
        self.status = status
        self.assigned_to = None

    def assign_ticket(self, employee_name):
        self.assigned_to = employee_name
        return f"Ticket {self.ticket_id} assigned to {employee_name}"

    def change_status(self, new_status):
        self.status = new_status
        return f"Ticket status updated: {self.status}"

    def display_details(self):
        assigned_to = self.assigned_to or "Unassigned"

        ticket_details = f"""
        Ticket Details
        ------------------------
        Ticket ID: {self.ticket_id}
        Issue Description: {self.issue_description}
        Priority: {self.priority}
        Status: {self.status}
        Assigned to: {assigned_to}
        """

        return ticket_details
