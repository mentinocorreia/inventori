from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column, Button, HTML,Field,Div
from crispy_forms.bootstrap import TabHolder,Tab
from django.db.models import Q
from .models import *
#from django_summernote.widgets import SummernoteWidget, SummernoteInplaceWidget

class DateInput(forms.DateInput):
	input_type = 'date'

#Formulariu Hadia no Estende Kontratu
class FunsionariuLisensaForm(forms.ModelForm):
	loron_hahu = forms.DateField(label='Loron Hahu', widget=DateInput())
	loron_hakotu = forms.DateField(label='Loron Hakotu', widget=DateInput())
	#half_hahu = forms.BooleanField(widget=forms.CheckboxInput(attrs={'value': 'True'}))
	#half_hakotu = forms.BooleanField(widget=forms.CheckboxInput(attrs={'value': 'True'}))
	class Meta:
		model = Lisensa

		fields = ['tipu','loron_hahu','half_hahu','loron_hakotu','half_hakotu','diresaun','obs']
		exclude = ['funsionariu', 'status']

	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)

		self.fields['tipu'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		#self.fields['loron_hahu'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		#self.fields['loron_hakotu'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		#self.fields['diresaun'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		self.fields['obs'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		
		#self.fields['funsionariu'].required = True
		# 80330230
		self.fields['tipu'].required = True
		self.fields['loron_hahu'].required = True
		self.fields['loron_hakotu'].required = True
		self.fields['half_hahu'].required = False
		self.fields['half_hakotu'].required = False

		self.helper = FormHelper()
		self.helper.form_method = 'post'
		self.helper.layout = Layout(
			TabHolder(
				Tab('Rejistu Lisensa',
					Row(
						Column('tipu', css_class='form-group col-md-3 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('loron_hahu', css_class='form-group col-md-3 mb-0'),
						Column('half_hahu', css_class='form-group col-md-3 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('loron_hakotu', css_class='form-group col-md-3 mb-0'),
						Column('half_hakotu', css_class='form-group col-md-3 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('diresaun', css_class='form-group col-md-6 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('obs', css_class='form-group col-md-9 mb-0'),
						css_class='form-row'
					),
					
					HTML(""" <div class="text-left mt-4"> <button class="btn btn-sm btn-labeled btn-info" type="submit" title="Save"><span class="btn-label"><i class='fa fa-save'></i></span> Save</button>"""),
					HTML("""  <button class="btn btn-sm btn-labeled btn-secondary" onclick=self.history.back()><span class="btn-label"><i class="fa fa-window-close"></i></span> Cancel</button></div>"""),
		
				css_id='ip'),

			),# end tab holder
			
		)
