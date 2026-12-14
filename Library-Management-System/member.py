class Member:
    def __init__(self, member_id, name, email):
        self.member_id = member_id
        self.name = name
        self.email = email

    def update_name(self, new_name):
        self.name = new_name

    def update_email(self, new_email):
        self.email = new_email

    def display_info(self):
        return (
            f"ID: {self.member_id} | Name: {self.name} | "
            f"Email: {self.email}"
        )

    def get_details(self):
        return [self.member_id, self.name, self.email]

    @classmethod
    def from_line(cls, line):
        # Turn the saved member details back into a Member object.
        member_id, name, email = line.split("|")
        return cls(int(member_id), name, email)
