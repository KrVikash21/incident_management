from django.test import TestCase

# Create your tests here.

#Write your tests cases for the utils functions and api views here.
from incident_management_app.utils import generate_incident_pdf, ensure_bucket
from incident_management_app.models import Incident
from rest_framework.test import APIClient
from rest_framework import status   
from rest_framework_simplejwt.tokens import RefreshToken

from django.contrib.auth import get_user_model

User = get_user_model()


class UtilsTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(email='testuser@example.com', password='testpass', first_name="Test", last_name="User")
       
        self.incident = Incident.objects.create(
            incident_type="Enterprise",
            incident_details="This is a test incident.",
            priority="High",
            status="Open",
            created_by=self.user
        )

    def test_generate_incident_pdf(self):
        pdf_buffer = generate_incident_pdf(self.incident)
        self.assertIsNotNone(pdf_buffer)
        self.assertGreater(len(pdf_buffer.getvalue()), 0)

    def test_ensure_bucket(self):
        bucket_name = "test-bucket"
        ensure_bucket(bucket_name)
        # Assuming minio_client is accessible here for testing
        from incident_management_app.utils import minio_client
        self.assertTrue(minio_client.bucket_exists(bucket_name))


class CreateIncidentAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(email='testuser@example.com', password='testpass', first_name="Test", last_name="User")
        refresh = RefreshToken.for_user(self.user)
        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {refresh.access_token}"
        )

    def test_create_incident(self):
        data = {
            "incident_type": "Enterprise",
            "incident_details": "Description of the new incident.",
            "priority": "Medium",
            "status": "Open"
        }
        response = self.client.post('/api/incidents/create', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['incident_type'], data['incident_type'])
        self.assertEqual(response.data['incident_details'], data['incident_details'])
        self.assertEqual(response.data['priority'], data['priority'])
        self.assertEqual(response.data['status'], data['status'])   
        incident = Incident.objects.get(incident_id=response.data["incident_id"])
        self.assertEqual(incident.created_by, self.user)

    def test_create_incident_invalid_data(self):
        data = {
            "incident_type": "",  # Invalid as incident_type is required
            "incident_details": "Description of the new incident.",
            "priority": "Medium",
            "status": "Open"
        }
        response = self.client.post('/api/incidents/create', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

#how to run this test cases.
#To run the test cases, use the following command in your terminal:
# python manage.py test incident_management_app 

