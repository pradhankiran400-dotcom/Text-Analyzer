from django.http import HttpResponse
from django.shortcuts import render
import string


from django.http import HttpResponse
from django.shortcuts import render
import string

def index(request):
    return render(request, 'index.html')

def analyze(request):
    djtext = request.POST.get('text', 'default')
    removepunc = request.POST.get('removepunc', 'off')
    capfirst = request.POST.get('capfirst', 'off')
    new = request.POST.get('newlineremover', 'off')
    small = request.POST.get('lower text','off')

    if removepunc == "on":
        punctuations = string.punctuation
        analyzed = ""
        for char in djtext:
            if char not in punctuations:
                analyzed = analyzed + char
        params = {'purpose': 'Removed Punctuations', 'analyzed_text': analyzed}
        djtext = analyzed
        
    
    if capfirst == 'on':
        analyzed = ''
        for char in djtext:
            analyzed = analyzed + char.upper()
        params = {'purpose': 'Capitalized Text', 'analyzed_text': analyzed}
        djtext = analyzed
        
    
    if(new=='on'):
        analyzed = '' 
        for char in djtext:
            if char != '\n':
                analyzed = analyzed + char
        params = {'purpose': 'NewLine Remover', 'analyzed_text': analyzed}
        djtext = analyzed

    elif(small == 'on'):
        analyzed = ''
        for char in djtext:
            analyzed = analyzed +char.lower()
        params = {'purpose': 'Lower the Text', 'analyzed_text': analyzed}
        return render(request,'analyze.html',params)

        
    if(removepunc != 'on' and capfirst != 'on' and new != 'on'):
        return HttpResponse("error")
    
    return render(request,'analyze.html',params)
    

