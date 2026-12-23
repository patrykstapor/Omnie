from django.test import TestCase
from django.urls import reverse


class StronaPagesTests(TestCase):
    def test_home_page_shows_programmer_intro_and_photo(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Patryk Stąpór')
        self.assertContains(response, 'Programista')
        self.assertContains(response, 'portret.jpg')
        self.assertContains(response, 'Politechniki Świętokrzyskiej')
        self.assertContains(response, 'EPO-TRANS')
        self.assertContains(response, 'Fabryka Wag Kalisto')
        self.assertContains(response, 'wózku inwalidzkim')
        self.assertContains(response, 'praca zdalna')
        self.assertNotContains(response, 'kierunek Informatyka')

    def test_about_page_loads(self):
        response = self.client.get(reverse('about'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'O mnie')
        self.assertContains(response, 'Patryk Stąpór')
        self.assertContains(response, 'Politechnika Świętokrzyska')
        self.assertContains(response, 'Informatyka')
        self.assertContains(response, 'EPO-TRANS')
        self.assertContains(response, 'Fabryka Wag Kalisto')
        self.assertContains(response, 'Programista C#')
        self.assertContains(response, 'Październik 2019 – kwiecień 2020')
        self.assertContains(response, 'Listopad 2020 – obecnie')
        self.assertContains(response, 'wózku inwalidzkim')
        self.assertContains(response, 'praca zdalna')

    def test_projects_page_lists_work(self):
        response = self.client.get(reverse('projects'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'PrognozaPogody')
        self.assertNotContains(response, 'Promy')

    def test_contact_page_shows_github(self):
        response = self.client.get(reverse('contact'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'github.com/patrykstapor')
        self.assertContains(response, 'Patryk Stąpór')
        self.assertContains(response, 'patrykstapor16@gmail.com')
        self.assertContains(response, 'praca zdalna')
        self.assertContains(response, 'https://www.linkedin.com/in/patryk-st%C4%85p%C3%B3r-033b64165/')
        self.assertContains(response, 'LinkedIn')
