class SearchService:

    def __init__(self, contacts):

        self.contacts = contacts
        self.search_index = {}

        self.build_index()

    def build_index(self):

        self.search_index = {}

        for contact in self.contacts:

            searchable_text = (
                contact.name + " " +
                contact.phone + " " +
                contact.email + " " +
                contact.address
            )

            searchable_text = searchable_text.lower()

            words = searchable_text.split()

            for word in words:

                if word not in self.search_index:
                    self.search_index[word] = []

                if contact not in self.search_index[word]:
                    self.search_index[word].append(contact)

    def search(self, query):

        query_terms = query.lower().split()

        if not query_terms:
            return []

        matching_contact_sets = []

        for query_term in query_terms:

            matching_contacts = set()

            for indexed_word, contacts in self.search_index.items():

                if query_term in indexed_word:
                    matching_contacts.update(contacts)

            if not matching_contacts:
                return []

            matching_contact_sets.append(matching_contacts)

        # Require every query term to match, while allowing terms to appear
        # in any order and in any searchable contact field.
        matching_contacts = set.intersection(*matching_contact_sets)

        # Preserve the original contact order in the returned results.
        return [
            contact
            for contact in self.contacts
            if contact in matching_contacts
        ]