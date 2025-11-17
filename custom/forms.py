from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column, Button, HTML
from django.db.models import Q
from .models import *

class DateInput(forms.DateInput):
	input_type = 'date'

class DivizaunForm(forms.ModelForm):
	class Meta:
		model = Divizaun
		fields = ['divizaun','sigla']
		labels = {
			"divizaun":"Naran Divizaun",
            "sigla":"Sigla"
		}
	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		self.helper = FormHelper()
		self.helper.form_method = 'post'
		self.helper.layout = Layout(
			Row(
				Column('divizaun', css_class='form-group col-md-6 mb-0'),
			),
			Row(
				Column('sigla', css_class='form-group col-md-6 mb-0'),
			),
			HTML(""" <div class="text-left mt-4"> <button class="btn btn-sm btn-labeled btn-info" type="submit" title="Save"><span class="btn-label"><i class='fa fa-save'></i></span> Save</button>"""),
			HTML("""  <button class="btn btn-sm btn-labeled btn-secondary" onclick=self.history.back()><span class="btn-label"><i class="fa fa-window-close"></i></span> Cancel</button></div>""")
		)

class DepartamentuForm(forms.ModelForm):
	class Meta:
		model = Departamentu
		fields = ['departamentu','sigla','divizaun']
		labels = {
			"departamentu":"Naran Departamentu",
            "sigla":"Sigla",
			"divizaun":"Naran Divizaun"
		}
	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		self.helper = FormHelper()
		self.helper.form_method = 'post'
		self.helper.layout = Layout(
			Row(
				Column('departamentu', css_class='form-group col-md-6 mb-0'),
			),
			Row(
				Column('sigla', css_class='form-group col-md-6 mb-0'),
			),
			Row(
				Column('divizaun', css_class='form-group col-md-6 mb-0'),
			),
			HTML(""" <div class="text-left mt-4"> <button class="btn btn-sm btn-labeled btn-info" type="submit" title="Save"><span class="btn-label"><i class='fa fa-save'></i></span> Save</button>"""),
			HTML("""  <button class="btn btn-sm btn-labeled btn-secondary" onclick=self.history.back()><span class="btn-label"><i class="fa fa-window-close"></i></span> Cancel</button></div>""")
		)

class PozisaunForm(forms.ModelForm):
	class Meta:
		model = Pozisaun
		fields = ['pozisaun']
		labels = {
			"pozisaun":"Naran Pozisaun"
		}
	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		self.helper = FormHelper()
		self.helper.form_method = 'post'
		self.helper.layout = Layout(
			Row(
				Column('pozisaun', css_class='form-group col-md-6 mb-0'),
			),
			HTML(""" <div class="text-left mt-4"> <button class="btn btn-sm btn-labeled btn-info" type="submit" title="Save"><span class="btn-label"><i class='fa fa-save'></i></span> Save</button>"""),
			HTML("""  <button class="btn btn-sm btn-labeled btn-secondary" onclick=self.history.back()><span class="btn-label"><i class="fa fa-window-close"></i></span> Cancel</button></div>""")
		)

class FunsaunForm(forms.ModelForm):
	class Meta:
		model = Funsaun
		fields = ['funsaun','pozisaun','sigla']
		labels = {
			"funsaun":"Naran Funsaun",
			"pozisaun":"Naran Pozisaun",
            "sigla":"Sigla"
		}
	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		self.helper = FormHelper()
		self.helper.form_method = 'post'
		self.helper.layout = Layout(
			Row(
				Column('funsaun', css_class='form-group col-md-9 mb-0'),
			),
			Row(
				Column('pozisaun', css_class='form-group col-md-9 mb-0'),
			),
			Row(
				Column('sigla', css_class='form-group col-md-6 mb-0'),
			),
			HTML(""" <div class="text-left mt-4"> <button class="btn btn-sm btn-labeled btn-info" type="submit" title="Save"><span class="btn-label"><i class='fa fa-save'></i></span> Save</button>"""),
			HTML("""  <button class="btn btn-sm btn-labeled btn-secondary" onclick=self.history.back()><span class="btn-label"><i class="fa fa-window-close"></i></span> Cancel</button></div>""")
		)

class MunisipiuForm(forms.ModelForm):
	class Meta:
		model = Munisipiu
		fields = ['munisipiu','sigla']
		labels = {
			"munisipiu":"Naran Munisipiu",
            "sigla":"Sigla"
		}
	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		self.helper = FormHelper()
		self.helper.form_method = 'post'
		self.helper.layout = Layout(
			Row(
				Column('munisipiu', css_class='form-group col-md-6 mb-0'),
			),
			Row(
				Column('sigla', css_class='form-group col-md-6 mb-0'),
			),
			HTML(""" <div class="text-left mt-4"> <button class="btn btn-sm btn-labeled btn-info" type="submit" title="Save"><span class="btn-label"><i class='fa fa-save'></i></span> Save</button>"""),
			HTML("""  <button class="btn btn-sm btn-labeled btn-secondary" onclick=self.history.back()><span class="btn-label"><i class="fa fa-window-close"></i></span> Cancel</button></div>""")
		)

class PostuForm(forms.ModelForm):
	class Meta:
		model = Postu
		fields = ['postu','munisipiu']
		labels = {
			"Postu":"Naran Postu",
			"munisipiu":"Naran Munisipiu"
		}
	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		self.helper = FormHelper()
		self.helper.form_method = 'post'
		self.helper.layout = Layout(
			Row(
				Column('postu', css_class='form-group col-md-6 mb-0'),
			),
			Row(
				Column('munisipiu', css_class='form-group col-md-6 mb-0'),
			),
			HTML(""" <div class="text-left mt-4"> <button class="btn btn-sm btn-labeled btn-info" type="submit" title="Save"><span class="btn-label"><i class='fa fa-save'></i></span> Save</button>"""),
			HTML("""  <button class="btn btn-sm btn-labeled btn-secondary" onclick=self.history.back()><span class="btn-label"><i class="fa fa-window-close"></i></span> Cancel</button></div>""")
		)

class SukuForm(forms.ModelForm):
	class Meta:
		model = Suku
		fields = ['suku','postu']
		labels = {
			"suku":"Naran Suku",
			"postu":"Naran postu"
		}
	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		self.helper = FormHelper()
		self.helper.form_method = 'post'
		self.helper.layout = Layout(
			Row(
				Column('suku', css_class='form-group col-md-6 mb-0'),
			),
			Row(
				Column('postu', css_class='form-group col-md-6 mb-0'),
			),
			HTML(""" <div class="text-left mt-4"> <button class="btn btn-sm btn-labeled btn-info" type="submit" title="Save"><span class="btn-label"><i class='fa fa-save'></i></span> Save</button>"""),
			HTML("""  <button class="btn btn-sm btn-labeled btn-secondary" onclick=self.history.back()><span class="btn-label"><i class="fa fa-window-close"></i></span> Cancel</button></div>""")
		)

class FeriaduForm(forms.ModelForm):
	loron = forms.DateField(label='Loron Feriadu', widget=DateInput())
	class Meta:
		model = Feriadu
		fields = ['loron','feriadu','tipu']
		labels = {
			"loron":"Loron Feriadu",
			"feriadu":"Feriadu",
            "tipu":"Tipu Feriadu"
		}
	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		self.helper = FormHelper()
		self.helper.form_method = 'post'
		self.helper.layout = Layout(
			Row(
				Column('loron', css_class='form-group col-md-6 mb-0'),
			),
			Row(
				Column('feriadu', css_class='form-group col-md-4 mb-0'),
			),
			Row(
				Column('tipu', css_class='form-group col-md-4 mb-0'),
			),
			HTML(""" <div class="text-left mt-4"> <button class="btn btn-sm btn-labeled btn-info" type="submit" title="Save"><span class="btn-label"><i class='fa fa-save'></i></span> Save</button>"""),
			HTML("""  <button class="btn btn-sm btn-labeled btn-secondary" onclick=self.history.back()><span class="btn-label"><i class="fa fa-window-close"></i></span> Cancel</button></div>""")
		)