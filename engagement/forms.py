
from pathlib import Path

from django import forms

from .models import JobApplication
from .models import VolunteerApplication
from .models import MMCTestimonial

class JobApplicationForm(forms.ModelForm):

    class Meta:
        model = JobApplication

        fields = [
            "full_name",
            "email",
            "phone",
            "area_of_expertise",
            "sector",
            "language",
            "availability",
            "cv_or_sample_work",
            "daily_rate_expectation",
        ]

        widgets = {
            "full_name": forms.TextInput(attrs={
                "placeholder": "Enter your full name",
                "autocomplete": "name",
                "class": "form-input",
            }),

            "email": forms.EmailInput(attrs={
                "placeholder": "you@example.com",
                "autocomplete": "email",
                "class": "form-input",
            }),

            "phone": forms.TextInput(attrs={
                "placeholder": "Enter your phone number",
                "autocomplete": "tel",
                "class": "form-input",
            }),

            "area_of_expertise": forms.TextInput(attrs={
                "placeholder": "e.g. Project Management, Engineering",
                "class": "form-input",
            }),

            "sector": forms.TextInput(attrs={
                "placeholder": "e.g. Humanitarian, Infrastructure, Health",
                "class": "form-input",
            }),

            "language": forms.TextInput(attrs={
                "placeholder": "e.g. English, Bangla",
                "class": "form-input",
            }),

            "availability": forms.TextInput(attrs={
                "placeholder": "e.g. Full-time, Part-time, Immediate",
                "class": "form-input",
            }),

            "cv_or_sample_work": forms.ClearableFileInput(attrs={
                "class": "form-input",
                "accept": ".pdf,.doc,.docx",
            }),

            "daily_rate_expectation": forms.NumberInput(attrs={
                "placeholder": "Enter expected daily rate (optional)",
                "min": "0",
                "step": "0.01",
                "class": "form-input",
            }),
        }

    def clean_phone(self):
        phone = self.cleaned_data["phone"].strip()

        if len(phone) < 7 or len(phone) > 30:
            raise forms.ValidationError(
                "Please enter a valid phone number."
            )

        return phone

    def clean_cv_or_sample_work(self):
        uploaded_file = self.cleaned_data.get("cv_or_sample_work")

        if not uploaded_file:
            raise forms.ValidationError(
                "Please upload your CV or sample work."
            )

        allowed_extensions = {".pdf", ".doc", ".docx"}
        extension = Path(uploaded_file.name).suffix.lower()

        if extension not in allowed_extensions:
            raise forms.ValidationError(
                "Upload a PDF, DOC, or DOCX file."
            )

        max_size = 5 * 1024 * 1024

        if uploaded_file.size > max_size:
            raise forms.ValidationError(
                "The file must not exceed 5 MB."
            )

        return uploaded_file


class VolunteerApplicationForm(forms.ModelForm):

    class Meta:
        model = VolunteerApplication

        fields = [
            "full_name",
            "email",
            "phone",
            "location",
            "skills_and_experience",
            "motivation",
            "availability",
            "cv_or_supporting_document",
        ]

        widgets = {
            "full_name": forms.TextInput(attrs={
                "class": "form-input",
                "placeholder": "Enter your full name",
            }),
            "email": forms.EmailInput(attrs={
                "class": "form-input",
                "placeholder": "Enter your email address",
            }),
            "phone": forms.TextInput(attrs={
                "class": "form-input",
                "placeholder": "Enter your phone number",
            }),
            "location": forms.TextInput(attrs={
                "class": "form-input",
                "placeholder": "City or country",
            }),
            "skills_and_experience": forms.Textarea(attrs={
                "class": "form-input",
                "rows": 4,
                "placeholder": "Describe your relevant skills and experience",
            }),
            "motivation": forms.Textarea(attrs={
                "class": "form-input",
                "rows": 4,
                "placeholder": "Why would you like to volunteer with MMC?",
            }),
            "availability": forms.TextInput(attrs={
                "class": "form-input",
                "placeholder": "e.g. Weekends or weekdays",
            }),
        }

    def clean_cv_or_supporting_document(self):
        uploaded_file = self.cleaned_data.get(
            "cv_or_supporting_document"
        )

        if uploaded_file:
            max_size = 5 * 1024 * 1024  # 5 MB

            if uploaded_file.size > max_size:
                raise forms.ValidationError(
                    "File size must not exceed 5 MB."
                )

            allowed_extensions = (".pdf", ".doc", ".docx")

            filename = uploaded_file.name.lower()

            if not filename.endswith(allowed_extensions):
                raise forms.ValidationError(
                    "Only PDF, DOC, and DOCX files are allowed."
                )

        return uploaded_file




# ============================================================
# PARTNER WITH US - PARTNERSHIP ENQUIRY FORM
# ============================================================

from django import forms
from .models import PartnershipEnquiry



class PartnershipEnquiryForm(forms.ModelForm):

    engagement_types = forms.MultipleChoiceField(
        choices=PartnershipEnquiry.ENGAGEMENT_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=True,
        label="Partnership interests",
    )

    safeguarding_acknowledged = forms.BooleanField(
        required=True,
        label="I acknowledge MMC's safeguarding requirements.",
    )

    class Meta:
        model = PartnershipEnquiry

        fields = [
            "organisation_name",
            "organisation_type",
            "contact_person",
            "role",
            "email",
            "phone",
            "engagement_types",
            "country_or_district",
            "expected_timeline",
            "message",
            "how_did_you_hear",
            "safeguarding_acknowledged",
        ]

        widgets = {
            "organisation_name": forms.TextInput(attrs={
                "class": "w-full rounded-xl border border-slate-300 px-4 py-3",
                "placeholder": "Organisation name",
            }),
            "organisation_type": forms.Select(attrs={
                "class": "w-full rounded-xl border border-slate-300 px-4 py-3",
            }),
            "contact_person": forms.TextInput(attrs={
                "class": "w-full rounded-xl border border-slate-300 px-4 py-3",
                "placeholder": "Full name",
            }),
            "role": forms.TextInput(attrs={
                "class": "w-full rounded-xl border border-slate-300 px-4 py-3",
                "placeholder": "Your role",
            }),
            "email": forms.EmailInput(attrs={
                "class": "w-full rounded-xl border border-slate-300 px-4 py-3",
                "placeholder": "Work email address",
            }),
            "phone": forms.TextInput(attrs={
                "class": "w-full rounded-xl border border-slate-300 px-4 py-3",
                "placeholder": "Phone number",
            }),
            "country_or_district": forms.TextInput(attrs={
                "class": "w-full rounded-xl border border-slate-300 px-4 py-3",
                "placeholder": "Country or district",
            }),
            "expected_timeline": forms.TextInput(attrs={
                "class": "w-full rounded-xl border border-slate-300 px-4 py-3",
                "placeholder": "Expected timeline",
            }),
            "message": forms.Textarea(attrs={
                "class": "w-full rounded-xl border border-slate-300 px-4 py-3",
                "rows": 5,
                "placeholder": "Tell us about your partnership interests.",
            }),
            "how_did_you_hear": forms.Select(attrs={
                "class": "w-full rounded-xl border border-slate-300 px-4 py-3",
            }),
        }

    def clean_engagement_types(self):
        return list(self.cleaned_data["engagement_types"])

    def clean_organisation_name(self):
        return self.cleaned_data["organisation_name"].strip()

    def clean_contact_person(self):
        return self.cleaned_data["contact_person"].strip()

    def clean_message(self):
        return self.cleaned_data["message"].strip()







class PublicMMCTestimonialForm(forms.ModelForm):

    supplier_services = forms.MultipleChoiceField(
        choices=MMCTestimonial.SUPPLIER_SERVICE_CHOICES,
        required=False,
        widget=forms.CheckboxSelectMultiple,
    )

    partner_engagement = forms.MultipleChoiceField(
        choices=MMCTestimonial.PARTNER_ENGAGEMENT_CHOICES,
        required=False,
        widget=forms.CheckboxSelectMultiple,
    )

    donor_support = forms.MultipleChoiceField(
        choices=MMCTestimonial.DONOR_SUPPORT_CHOICES,
        required=False,
        widget=forms.CheckboxSelectMultiple,
    )

    class Meta:
        model = MMCTestimonial

        # Only public submission fields.
        # Publishing controls are deliberately excluded.
        fields = [
            "audience",
            "speaking_as",
            "name",
            "show_name_as",
            "role",
            "organisation_name",
            "organisation_type",
            "location",
            "photo",
            "employee_relationship",
            "supplier_services",
            "partner_engagement",
            "donor_support",
            "period",
            "project",
            "quote",
            "consent_confirmed",
            "organisation_authorised",
        ]

        widgets = {
            "quote": forms.Textarea(attrs={
                "rows": 6,
                "maxlength": 3000,
                "placeholder": "Share your experience with MMC...",
            }),
            "period": forms.TextInput(attrs={
                "placeholder": "Example: 2021 to 2024",
            }),
            "consent_confirmed": forms.CheckboxInput(),
            "organisation_authorised": forms.CheckboxInput(),
        }

    def clean(self):
        cleaned_data = super().clean()

        audience = cleaned_data.get("audience")
        speaking_as = cleaned_data.get("speaking_as")

        if audience == "employee":
            cleaned_data["speaking_as"] = "individual"
            speaking_as = "individual"

        if audience == "employee":
            if not cleaned_data.get("employee_relationship"):
                self.add_error(
                    "employee_relationship",
                    "Please select your relationship with MMC."
                )

        elif audience == "supplier":
            if not cleaned_data.get("supplier_services"):
                self.add_error(
                    "supplier_services",
                    "Please select at least one service."
                )

        elif audience == "partner":
            if not cleaned_data.get("partner_engagement"):
                self.add_error(
                    "partner_engagement",
                    "Please select at least one engagement type."
                )

        elif audience == "donor":
            if not cleaned_data.get("donor_support"):
                self.add_error(
                    "donor_support",
                    "Please select at least one support type."
                )

        if speaking_as == "organisation":

            if not cleaned_data.get("organisation_name"):
                self.add_error(
                    "organisation_name",
                    "Organisation name is required."
                )

            if not cleaned_data.get("organisation_type"):
                self.add_error(
                    "organisation_type",
                    "Organisation type is required."
                )

            if not cleaned_data.get("organisation_authorised"):
                self.add_error(
                    "organisation_authorised",
                    "Organisation authorisation is required."
                )

        if not cleaned_data.get("consent_confirmed"):
            self.add_error(
                "consent_confirmed",
                "You must confirm consent before submitting."
            )

        quote = cleaned_data.get("quote", "")

        if quote and len(quote.split()) > 300:
            self.add_error(
                "quote",
                "Your testimonial cannot exceed 300 words."
            )

        return cleaned_data

