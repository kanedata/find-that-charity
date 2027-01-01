from unittest.mock import patch

from django.http import Http404

from ftc.models import Organisation

from ftc.query import OrganisationSearch, get_linked_organisations, get_organisation
from ftc.tests import TestCase


class QueryTests(TestCase):
    def test_get_organisation(self):
        org = get_organisation("GB-CHC-1234")
        self.assertEqual(org.name, "Test organisation")

    def test_get_organisations(self):
        org = get_organisation("GB-CHC-5")
        self.assertEqual(org.name, "Test organisation 2")

    def test_get_organisation_multiple_objects_falls_back_to_related_ids(self):
        with patch(
            "ftc.query.Organisation.objects.get",
            side_effect=Organisation.MultipleObjectsReturned,
        ):
            org = get_organisation("GB-CHC-5")

        self.assertEqual(org.name, "Test organisation 2")

    def test_get_organisation_404(self):
        with self.assertRaises(Http404):
            get_organisation("XX-XXX-3456")

    def test_get_linked_organisation(self):
        org = get_linked_organisations("GB-CHC-1234")
        self.assertEqual(org.name, "Test organisation")
        self.assertEqual(len(org.records), 1)

    def test_get_linked_organisations(self):
        org = get_linked_organisations("GB-CHC-5")
        self.assertEqual(org.name, "Test organisation 2")
        self.assertEqual(len(org.records), 3)

    def test_get_linked_organisations_404(self):
        with self.assertRaises(Http404):
            get_linked_organisations("XX-XXX-3456")

    def test_organisation_search(self):
        s = OrganisationSearch()
        self.assertIsNone(s.term)

    def test_organisation_search_set_criteria(self):
        s = OrganisationSearch()
        self.assertIsNone(s.term)
