from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column, Button, HTML,Field,Div
from crispy_forms.bootstrap import TabHolder,Tab
from django.db.models import Q
from .models import *
#from django_summernote.widgets import SummernoteWidget, SummernoteInplaceWidget

class DateInput(forms.DateInput):
	input_type = 'date'

#Formulariu Rejistu Funsionariu
class FunsionariuForm(forms.ModelForm):
	data_moris = forms.DateField(label='Loron Moris', widget=DateInput())
	class Meta:
		model = Funsionariu
		fields = ['nu_identifikasaun','nu_funsionariu','naran','apelidu','sexu','estadu_sivil','fatin_moris','data_moris','hela_fatin',\
				'altura','tipu_ran','nivel_estudu','area_estudu','instituisaun','status_estudu','tinan_estudu',\
				'munisipiu','postu','suku','aldeia','kontaktu','email_pessoal','email_ofisial','anexu','imajen'				
				]
				
		#model1 = Kontratu
		#fields1 = ['funsionariu','pozisuan','departamentu','tipu_kontratu','obs']
				
		#model2 = DtlKontratu
		#fields1 = ['kontratu','salariu','kontratu_inisiu','kontratu_remata','obs']

	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		self.fields['nu_identifikasaun'].required = True
		self.fields['imajen'].required = True
		self.fields['anexu'].required = False
		self.fields['email_pessoal'].required = False
		self.fields['email_ofisial'].required = False
		# 80330230
		self.fields['apelidu'].required = False
		self.fields['data_moris'].required = False
		self.fields['munisipiu'].queryset = Munisipiu.objects.all()
		self.fields['postu'].queryset = Postu.objects.none()
		self.fields['suku'].queryset = Suku.objects.none()

		if 'munisipiu' in self.data:
			try:
				munisipiu = int(self.data.get('munisipiu'))
				self.fields['postu'].queryset = Postu.objects.filter(munisipiu__id=munisipiu).order_by('postu')
			except (ValueError, TypeError):
				pass
		elif self.instance.pk:
			self.fields['postu'].queryset = self.instance.munisipiu.postu_set.order_by('postu')

		if 'postu' in self.data:
			try:
				postu = int(self.data.get('postu'))
				self.fields['suku'].queryset = Suku.objects.filter(postu__id=postu).order_by('suku')
			except (ValueError, TypeError):
				pass
		elif self.instance.pk:
			self.fields['suku'].queryset = self.instance.postu.suku_set.order_by('suku')

		self.helper = FormHelper()
		self.helper.form_method = 'post'
		self.helper.layout = Layout(
			TabHolder(
				Tab('Identidade Pesoal',
					Row(
						Column('nu_identifikasaun', css_class='form-group col-md-3 mb-0'),
						Column('nu_funsionariu', css_class='form-group col-md-3 mb-0'),
						Column('naran', css_class='form-group col-md-3 mb-0'),
						Column('apelidu', css_class='form-group col-md-3 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('sexu', css_class='form-group col-md-2 mb-0'),
						Column('estadu_sivil', css_class='form-group col-md-3 mb-0'),
						Column('altura', css_class='form-group col-md-3 mb-0'),
						Column('tipu_ran', css_class='form-group col-md-3 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('fatin_moris', css_class='form-group col-md-3 mb-0'),
						Column('data_moris', css_class='form-group col-md-3 mb-0'),
						Column('hela_fatin', css_class='form-group col-md-3 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('munisipiu', css_class='form-group col-md-3 mb-0'),
						Column('postu', css_class='form-group col-md-3 mb-0'),
						Column('suku', css_class='form-group col-md-3 mb-0'),
						Column('aldeia', css_class='form-group col-md-3 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('nivel_estudu', css_class='form-group col-md-4 mb-0'),
						Column('area_estudu', css_class='form-group col-md-4 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('instituisaun', css_class='form-group col-md-4 mb-0'),
						Column('status_estudu', css_class='form-group col-md-4 mb-0'),
						Column('tinan_estudu', css_class='form-group col-md-4 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('kontaktu', css_class='form-group col-md-4 mb-0'),
						Column('email_pessoal', css_class='form-group col-md-4 mb-0'),
						Column('email_ofisial', css_class='form-group col-md-4 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('imajen', css_class='form-group col-md-4 mb-0', onchange="myFunction()"),
						Column('anexu', css_class='form-group col-md-4 mb-0', onchange="myFunction()"),
						css_class='form-row'
					),
		
				css_id='ip'),

				Tab('Entidade Serbisu',
					HTML(""" {% load crispy_forms_tags %} {% crispy form1 %} <hr> """),

					HTML(""" <div class="text-left mt-4"> <button class="btn btn-sm btn-labeled btn-info" type="submit" title="Save"><span class="btn-label"><i class='fa fa-save'></i></span> Save</button>"""),
					HTML("""  <button class="btn btn-sm btn-labeled btn-secondary" onclick=self.history.back()><span class="btn-label"><i class="fa fa-window-close"></i></span> Cancel</button></div>"""),
		
				css_id='ks'),

			),# end tab holder
			
		)

#Formulariu Aumenta Kontratu
class FatinSerbisuForm(forms.ModelForm):
	kontratu_inisiu = forms.DateField(label='Kontratu Inisiu', widget=DateInput())
	kontratu_remata = forms.DateField(label='Kontratu Remata', widget=DateInput())
	class Meta:
		model = FatinSerbisu

		fields = ['pozisaun','funsaun','hierarkia','nivel','grau','salariu','salariu1','fundus','kontratu_inisiu','kontratu_remata','divizaun','departamentu','tipu_kontratu','file','obs_kontratu']
		exclude = ['funsionariu']
		
		labels = {
			"hierarkia":"Kategoria",
            "salariu":"Eskalaun",
			"divizaun":"Diresaun",
		}

	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)

		self.fields['pozisaun'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		self.fields['funsaun'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		self.fields['salariu'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		self.fields['kontratu_inisiu'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		self.fields['kontratu_remata'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		self.fields['divizaun'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		self.fields['departamentu'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		self.fields['tipu_kontratu'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		self.fields['obs_kontratu'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})

		#self.fields['funsionariu'].required = True
		# 80330230
		self.fields['pozisaun'].required = True
		self.fields['funsaun'].required = False
		self.fields['hierarkia'].required = False
		self.fields['nivel'].required = False
		self.fields['grau'].required = False
		self.fields['salariu'].required = False
		self.fields['fundus'].required = True
		self.fields['salariu1'].required = False
		self.fields['divizaun'].required = False
		self.fields['departamentu'].required = False
		self.fields['file'].required = False
		self.fields['kontratu_remata'].required = False

		self.fields['divizaun'].queryset = Divizaun.objects.all()
		self.fields['departamentu'].queryset = Departamentu.objects.none()
		
		self.fields['hierarkia'].queryset = Hierarkia.objects.all()
		self.fields['grau'].queryset = Grau.objects.none()
		self.fields['nivel'].queryset = Nivel.objects.none()
		self.fields['salariu'].queryset = Salariu.objects.none()

		
		if 'divizaun' in self.data:
			try:
				divizaun = int(self.data.get('divizaun'))
				self.fields['departamentu'].queryset = Departamentu.objects.filter(divizaun__id=divizaun).order_by('departamentu')
			except (ValueError, TypeError):
				pass
		elif self.instance.pk:
			self.fields['departamentu'].queryset = self.instance.divizaun.departamentu_set.order_by('departamentu')

		if 'hierarkia' in self.data:
			try:
				hierarkia = int(self.data.get('hierarkia'))
				self.fields['grau'].queryset = Grau.objects.filter(hierarkia__id=hierarkia).order_by('grau')
			except (ValueError, TypeError):
				pass
		elif self.instance.pk:
			self.fields['grau'].queryset = self.instance.hierarkia.grau_set.order_by('grau')

		if 'grau' in self.data:
			try:
				grau = int(self.data.get('grau'))
				self.fields['nivel'].queryset = Nivel.objects.filter(grau__id=grau).order_by('nivel')
			except (ValueError, TypeError):
				pass
		elif self.instance.pk:
			self.fields['nivel'].queryset = self.instance.grau.nivel_set.order_by('nivel')

		if 'nivel' in self.data:
			try:
				nivel = int(self.data.get('nivel'))
				self.fields['salariu'].queryset = Salariu.objects.filter(nivel__id=nivel).order_by('nivel_id')
			except (ValueError, TypeError):
				pass
		elif self.instance.pk:
			self.fields['salariu'].queryset = self.instance.nivel.salariu_set.order_by('nivel_id')
			

		self.helper = FormHelper()
		self.helper.form_method = 'post'
		self.helper.layout = Layout(
					Row(
						Column('pozisaun', css_class='form-group col-md-3 mb-0'),
						Column('funsaun', css_class='form-group col-md-3 mb-0'),
						Column('divizaun', css_class='form-group col-md-3 mb-0'),
						Column('departamentu', css_class='form-group col-md-3 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('hierarkia', css_class='form-group col-md-3 mb-0'),
						Column('grau', css_class='form-group col-md-3 mb-0'),
						Column('nivel', css_class='form-group col-md-3 mb-0'),
						Column('salariu', css_class='form-group col-md-3 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('salariu1', css_class='form-group col-md-3 mb-0'),
						Column('fundus', css_class='form-group col-md-3 mb-0'),
						Column('kontratu_inisiu', css_class='form-group col-md-3 mb-0'),
						Column('kontratu_remata', css_class='form-group col-md-3 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('tipu_kontratu', css_class='form-group col-md-3 mb-0'),
						Column('file', css_class='form-group col-md-4 mb-0', onchange="myFunction()"),
						css_class='form-row'
					),
					Row(
						Column('obs_kontratu', css_class='form-group col-md-6 mb-0'),
						css_class='form-row'
					),
				)

#Formulariu Hadia Dadus Pesoal
class FunsionariuIdentidadeForm(forms.ModelForm):
	data_moris = forms.DateField(label='Loron Moris', widget=DateInput())
	class Meta:
		model = Funsionariu
		fields = ['nu_identifikasaun','nu_funsionariu','naran','apelidu','sexu','estadu_sivil','fatin_moris','data_moris','hela_fatin',\
				'altura','tipu_ran','nivel_estudu','area_estudu','instituisaun','status_estudu','tinan_estudu',\
				'munisipiu','postu','suku','aldeia','kontaktu','email_pessoal','email_ofisial','anexu','imajen'				
				]
				
		#model1 = Kontratu
		#fields1 = ['funsionariu','pozisuan','departamentu','tipu_kontratu','obs']
				
		#model2 = DtlKontratu
		#fields1 = ['kontratu','salariu','kontratu_inisiu','kontratu_remata','obs']

	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		self.fields['nu_identifikasaun'].required = True
		self.fields['imajen'].required = True
		self.fields['anexu'].required = True
		# 80330230
		self.fields['naran'].required = True
		self.fields['apelidu'].required = True
		self.fields['data_moris'].required = False

		self.helper = FormHelper()
		self.helper.form_method = 'post'
		self.helper.layout = Layout(
			TabHolder(
				Tab('Identidade Pesoal',
				
					Row(
						Column('nu_identifikasaun', css_class='form-group col-md-3 mb-0'),
						Column('nu_funsionariu', css_class='form-group col-md-3 mb-0'),
						Column('naran', css_class='form-group col-md-3 mb-0'),
						Column('apelidu', css_class='form-group col-md-3 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('sexu', css_class='form-group col-md-2 mb-0'),
						Column('estadu_sivil', css_class='form-group col-md-3 mb-0'),
						Column('altura', css_class='form-group col-md-3 mb-0'),
						Column('tipu_ran', css_class='form-group col-md-3 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('fatin_moris', css_class='form-group col-md-3 mb-0'),
						Column('data_moris', css_class='form-group col-md-3 mb-0'),
						Column('hela_fatin', css_class='form-group col-md-3 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('munisipiu', css_class='form-group col-md-3 mb-0'),
						Column('postu', css_class='form-group col-md-3 mb-0'),
						Column('suku', css_class='form-group col-md-3 mb-0'),
						Column('aldeia', css_class='form-group col-md-3 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('nivel_estudu', css_class='form-group col-md-4 mb-0'),
						Column('area_estudu', css_class='form-group col-md-4 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('instituisaun', css_class='form-group col-md-4 mb-0'),
						Column('status_estudu', css_class='form-group col-md-4 mb-0'),
						Column('tinan_estudu', css_class='form-group col-md-4 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('kontaktu', css_class='form-group col-md-4 mb-0'),
						Column('email_pessoal', css_class='form-group col-md-4 mb-0'),
						Column('email_ofisial', css_class='form-group col-md-4 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('imajen', css_class='form-group col-md-4 mb-0', onchange="myFunction()"),
						Column('anexu', css_class='form-group col-md-4 mb-0', onchange="myFunction()"),
						css_class='form-row'
					),
					
					HTML(""" <div class="text-left mt-4"> <button class="btn btn-sm btn-labeled btn-info" type="submit" title="Save"><span class="btn-label"><i class='fa fa-save'></i></span> Save</button>"""),
					HTML("""  <button class="btn btn-sm btn-labeled btn-secondary" onclick=self.history.back()><span class="btn-label"><i class="fa fa-window-close"></i></span> Cancel</button></div>"""),
		
				css_id='ip'),

			),# end tab holder
			
		)

#Formulariu Hadia no Estende Kontratu
class FunsionariuFSerbisuForm(forms.ModelForm):
	kontratu_inisiu = forms.DateField(label='Kontratu Inisiu', widget=DateInput())
	kontratu_remata = forms.DateField(label='Kontratu Remata', widget=DateInput())
	class Meta:
		model = FatinSerbisu

		fields = ['pozisaun','funsaun','hierarkia','nivel','grau','salariu','salariu1','fundus','kontratu_inisiu','kontratu_remata','divizaun','departamentu','tipu_kontratu','file','obs_kontratu']
		exclude = ['funsionariu']
		
		labels = {
			"hierarkia":"Kategoria",
            "salariu":"Eskalaun",
			"divizaun":"Diresaun",
		}

	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)

		self.fields['pozisaun'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		self.fields['funsaun'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		self.fields['salariu'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		self.fields['salariu1'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		self.fields['fundus'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		self.fields['kontratu_inisiu'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		self.fields['kontratu_remata'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		self.fields['divizaun'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		self.fields['departamentu'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		self.fields['tipu_kontratu'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		self.fields['file'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		self.fields['obs_kontratu'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})

		#self.fields['funsionariu'].required = True
		# 80330230
		self.fields['pozisaun'].required = True
		self.fields['funsaun'].required = False
		self.fields['hierarkia'].required = False
		self.fields['grau'].required = False
		self.fields['nivel'].required = False
		self.fields['salariu'].required = False
		self.fields['salariu1'].required = False
		self.fields['fundus'].required = True
		self.fields['divizaun'].required = False
		self.fields['departamentu'].required = False
		self.fields['file'].required = False
		self.fields['kontratu_remata'].required = False

		self.fields['divizaun'].queryset = Divizaun.objects.all()
		self.fields['departamentu'].queryset = Departamentu.objects.none()
		
		self.fields['hierarkia'].queryset = Hierarkia.objects.all()
		self.fields['nivel'].queryset = Nivel.objects.none()
		self.fields['grau'].queryset = Grau.objects.none()
		self.fields['salariu'].queryset = Salariu.objects.none()

		
		if 'divizaun' in self.data:
			try:
				divizaun = int(self.data.get('divizaun'))
				self.fields['departamentu'].queryset = Departamentu.objects.filter(divizaun__id=divizaun).order_by('departamentu')
			except (ValueError, TypeError):
				pass
		elif self.instance.pk:
			if self.instance.divizaun:
				self.fields['departamentu'].queryset = self.instance.divizaun.departamentu_set.order_by('departamentu')
			else:
				self.fields['departamentu'].queryset = Departamentu.objects.none()

		if 'hierarkia' in self.data:
			try:
				hierarkia = int(self.data.get('hierarkia'))
				self.fields['grau'].queryset = Grau.objects.filter(hierarkia__id=hierarkia).order_by('grau')
			except (ValueError, TypeError):
				pass
		elif self.instance.pk:
			if self.instance.hierarkia:
				self.fields['grau'].queryset = self.instance.hierarkia.grau_set.order_by('grau')
			else:
				self.fields['grau'].queryset = Grau.objects.none()

		if 'grau' in self.data:
			try:
				grau = int(self.data.get('grau'))
				self.fields['nivel'].queryset = Nivel.objects.filter(grau__id=grau).order_by('nivel')
			except (ValueError, TypeError):
				pass
		elif self.instance.pk:
			if self.instance.grau:
				self.fields['nivel'].queryset = self.instance.grau.nivel_set.order_by('nivel')
			else:
				self.fields['nivel'].queryset = Nivel.objects.none()

		if 'nivel' in self.data:
			try:
				nivel = int(self.data.get('nivel'))
				self.fields['salariu'].queryset = Salariu.objects.filter(nivel__id=nivel).order_by('nivel_id')
			except (ValueError, TypeError):
				pass
		elif self.instance.pk:
			if self.instance.nivel:
				self.fields['salariu'].queryset = self.instance.nivel.salariu_set.order_by('nivel_id')
			else:
				self.fields['salariu'].queryset = Salariu.objects.none()

		self.helper = FormHelper()
		self.helper.form_method = 'post'
		self.helper.layout = Layout(
			TabHolder(
				Tab('Entidade Serbisu',
					Row(
						Column('pozisaun', css_class='form-group col-md-3 mb-0'),
						Column('funsaun', css_class='form-group col-md-3 mb-0'),
						Column('divizaun', css_class='form-group col-md-3 mb-0'),
						Column('departamentu', css_class='form-group col-md-3 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('hierarkia', css_class='form-group col-md-3 mb-0'),
						Column('grau', css_class='form-group col-md-3 mb-0'),
						Column('nivel', css_class='form-group col-md-3 mb-0'),
						Column('salariu', css_class='form-group col-md-3 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('salariu1', css_class='form-group col-md-3 mb-0'),
						Column('fundus', css_class='form-group col-md-3 mb-0'),
						Column('kontratu_inisiu', css_class='form-group col-md-3 mb-0'),
						Column('kontratu_remata', css_class='form-group col-md-3 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('tipu_kontratu', css_class='form-group col-md-3 mb-0'),
						Column('file', css_class='form-group col-md-4 mb-0', onchange="myFunction()"),
						css_class='form-row'
					),
					Row(
						Column('obs_kontratu', css_class='form-group col-md-6 mb-0'),
						css_class='form-row'
					),
					
					HTML(""" <div class="text-left mt-4"> <button class="btn btn-sm btn-labeled btn-info" type="submit" title="Save"><span class="btn-label"><i class='fa fa-save'></i></span> Save</button>"""),
					HTML("""  <button class="btn btn-sm btn-labeled btn-secondary" onclick=self.history.back()><span class="btn-label"><i class="fa fa-window-close"></i></span> Cancel</button></div>"""),
		
				css_id='ip'),

			),# end tab holder
			
		)

#Formulariu Hakotu Kontratu
class FunsionariuTSerbisuForm(forms.ModelForm):
	class Meta:
		model = FatinSerbisu

		fields = ['status_kontratu','obs_kontratu']
		exclude = ['funsionariu']

	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)

		self.fields['status_kontratu'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})
		self.fields['obs_kontratu'].widget.attrs.update({'min':0,'value':0,'oninput':"validity.valid||(value='');"})

		#self.fields['funsionariu'].required = True
		# 80330230
		self.fields['status_kontratu'].required = True
		self.fields['obs_kontratu'].required = True

		self.helper = FormHelper()
		self.helper.form_method = 'post'
		self.helper.layout = Layout(
			TabHolder(
				Tab('',
					Row(
						Column('status_kontratu', css_class='form-group col-md-4 mb-0'),
						css_class='form-row'
					),
					Row(
						Column('obs_kontratu', css_class='form-group col-md-6 mb-0'),
						css_class='form-row'
					),
					
					HTML(""" <div class="text-left mt-4"> <button class="btn btn-sm btn-labeled btn-info" type="submit" title="Save"><span class="btn-label"><i class='fa fa-save'></i></span> Save</button>"""),
					HTML("""  <button class="btn btn-sm btn-labeled btn-secondary" onclick=self.history.back()><span class="btn-label"><i class="fa fa-window-close"></i></span> Cancel</button></div>"""),
		
				css_id='ip'),

			),# end tab holder
			
		)
