from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column, Button, HTML
from django.db.models import Q
from .models import *

class DateInput(forms.DateInput):
	input_type = 'date'

class ViajemForm(forms.ModelForm):
	loron_hahu = forms.DateField(label='Loron Hahu', widget=DateInput())
	loron_remata = forms.DateField(label='Loron Remata', widget=DateInput())
	class Meta:
		model = Viajem
		fields = ['viajem','loron_hahu','loron_remata','responsavel','marka','xapa','kombustivel','obs']
		labels = {
			"viajem": "Atividade",
            "loron_hahu": "Loron Hahu",
            "loron_remata": "Loron Remata",
            "responsavel": "Responsavel Atividade",
	    	"marka": "Marka Veikulu",
		    "xapa": "Xapa Matrikula",
		    "kombustivel": "Kustu Kombustivel",
            "obs": "Observasaun"
		}
	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		self.helper = FormHelper()
		self.helper.form_method = 'post'
		self.helper.layout = Layout(
			Row(
				Column('viajem', css_class='form-group col-md-6 mb-0'),
				Column('responsavel', css_class='form-group col-md-6 mb-0'),
			),
			Row(
				Column('loron_hahu', css_class='form-group col-md-6 mb-0'),
				Column('loron_remata', css_class='form-group col-md-6 mb-0'),
			),
			Row(
				Column('marka', css_class='form-group col-md-4 mb-0'),
				Column('xapa', css_class='form-group col-md-4 mb-0'),
				Column('kombustivel', css_class='form-group col-md-4 mb-0'),
			),
			Row(
				Column('obs', css_class='form-group col-md-6 mb-0'),
			),
			HTML(""" <div class="text-left mt-4"> <button class="btn btn-sm btn-labeled btn-info" type="submit" title="Save"><span class="btn-label"><i class='fa fa-save'></i></span> Save</button>"""),
			HTML("""  <button class="btn btn-sm btn-labeled btn-secondary" onclick=self.history.back()><span class="btn-label"><i class="fa fa-window-close"></i></span> Cancel</button></div>""")
		)

class RuteForm(forms.ModelForm):
	loron_viajem = forms.DateField(label='Loron Viajem', widget=DateInput())
	class Meta:
		model = Rute
		fields = ['fatin_orijem','fatin_destinasaun','loron_viajem','objetivu']
		exclude = ['viajem']
		labels = {
            "fatin_orijem": "Fatin Orijem",
            "fatin_destinasaun": "Fatin Destinasaun",
            "loron_viajem": "Loron Viajem",
            "objetivu": "Objetivu"
		}
	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		self.helper = FormHelper()
		self.helper.form_method = 'post'
		self.helper.layout = Layout(
			Row(
				Column('loron_viajem', css_class='form-group col-md-6 mb-0'),
			),
			Row(
				Column('fatin_orijem', css_class='form-group col-md-4 mb-0'),
				Column('fatin_destinasaun', css_class='form-group col-md-4 mb-0'),
			),
			Row(
				Column('objetivu', css_class='form-group col-md-6 mb-0'),
			),
			HTML(""" <div class="text-left mt-4"> <button class="btn btn-sm btn-labeled btn-info" type="submit" title="Save"><span class="btn-label"><i class='fa fa-save'></i></span> Save</button>"""),
			HTML("""  <button class="btn btn-sm btn-labeled btn-secondary" onclick=self.history.back()><span class="btn-label"><i class="fa fa-window-close"></i></span> Cancel</button></div>""")
		)

class PessoalViajemForm(forms.ModelForm):
	class Meta:
		model = PessoalViajem
		fields = ['pessoal_viajem']
		exclude = ['viajem']
		labels = {
            "pessoal_viajem": "Pesoal Viajem",
		}
	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		self.helper = FormHelper()
		self.helper.form_method = 'post'
		self.helper.layout = Layout(
			Row(
				Column('pessoal_viajem', css_class='form-group col-md-4 mb-0'),
			),
			HTML(""" <div class="text-left mt-4"> <button class="btn btn-sm btn-labeled btn-info" type="submit" title="Save"><span class="btn-label"><i class='fa fa-save'></i></span> Save</button>"""),
			HTML("""  <button class="btn btn-sm btn-labeled btn-secondary" onclick=self.history.back()><span class="btn-label"><i class="fa fa-window-close"></i></span> Cancel</button></div>""")
		)