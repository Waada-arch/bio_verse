

# # Create your views here.
from django.shortcuts import render, redirect, HttpResponse
# from .models import Ecosystem, GovernanceProposal
# from .forms import EcosystemForm, ProposalForm
from django.contrib.auth import login, logout
from django.urls import reverse
from .forms import CustomUserCreationForm, ProposalForm
# from django.contrib.auth.forms import UserCreationForm
import os, time, io, requests, base64
from django.http import HttpResponse
from django.conf import settings
from magic_hour import Client
from PIL import Image
from openai import OpenAI
import pandas as pd
# def home(request):
#     ecosystems = Ecosystem.objects.order_by('-created_at')[:5]
#     proposals = GovernanceProposal.objects.filter(status='ACTIVE')
#     return render(request, 'home.html', {
#         'ecosystems': ecosystems,
#         'proposals': proposals
#     })

# def create_ecosystem(request):
#     if request.method == 'POST':
#         form = EcosystemForm(request.POST)
#         if form.is_valid():
#             ecosystem = form.save(commit=False)
#             ecosystem.created_by = request.user
#             ecosystem.save()
#             return redirect('home')
#     else:
#         form = EcosystemForm()
#     return render(request, 'create_ecosystem.html', {'form': form})

# def vote_proposal(request, proposal_id):
#     if request.method == 'POST':
#         proposal = GovernanceProposal.objects.get(id=proposal_id)
#         proposal.votes += 1
#         proposal.save()
#         return JsonResponse({'votes': proposal.votes})



def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('')
    else:
        form = CustomUserCreationForm()
    return render(request, 'register.html', {'form': form})

# def login_view(request):
#     # Implement custom login logic if needed
#     ...

# def logout_view(request):
#     logout(request)
#     return redirect('home')

# def profile(request):
#     if request.method == 'POST':
#         # Add profile update logic
#         ...
#     return render(request, 'profile.html')

# # Add to views.py
# def simulate_editing(request):
#     if request.method == 'POST':
#         sequence = request.POST.get('dna_sequence')
#         edits = json.loads(request.POST.get('edits'))
#         # Add AI-powered simulation logic here
#         modified_sequence = perform_crispr_edits(sequence, edits)
#         return JsonResponse({'modified_sequence': modified_sequence})

# def simulator(request):
#     return render(request, 'simulator.html')

# def governance_dashboard(request):
#     proposals = GovernanceProposal.objects.all()
#     return render(request, 'governance.html', {'proposals': proposals})

# def simulator(request):
#     return render(request, 'simulator.html')

# def home(request):
#     return render(request, 'home.html')  # Note the 'main/' prefix



# def register(request):
#     if request.method == 'POST':
#         form = CustomUserCreationForm(request.POST)
#         if form.is_valid():
#             user = form.save()
#             login(request, user)
#             return redirect('home')
#     else:
#         form = CustomUserCreationForm()
#     return render(request, 'register.html', {'form': form})
openrouter_key = os.getenv("OPENROUTER_KEY")
ds_client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=openrouter_key,
    default_headers={
        "HTTP-Referer": "http://localhost:8000",
        "X-Title": "Bioverse Nexus"
    }
) if openrouter_key else None

def generate_chat_details(prompt_text):
    if ds_client is None:
        return "AI details unavailable: configure OPENROUTER_KEY."
    try:
        res = ds_client.chat.completions.create(
            model="deepseek/deepseek-r1",
            messages=[{"role":"user","content":prompt_text}]
        )
        return res.choices[0].message.content
    except Exception as e:
        print("DeepSeek error:", e)
        return "Details unavailable."
    
def generate_image(prompt, mh_token):
    if not mh_token:
        return "AI image unavailable: configure MAGIC_HOUR_API_KEY."
    client = Client(token=mh_token)
    try:
        create_res = client.v1.ai_image_generator.create(
            image_count=1,
            orientation="landscape",
            style={"prompt": prompt}
        )
        img_id = create_res.id
        print("Image queued, id:", img_id)

        # Poll
        while True:
            res = client.v1.image_projects.get(id=img_id)
            print("Status:", res.status)
            if res.status == "complete":
                img_url = res.downloads[0].url
                r = requests.get(img_url)
                r.raise_for_status()
                img = Image.open(io.BytesIO(r.content))
                buff = io.BytesIO()
                img.save(buff, format="PNG")
                buff.seek(0)
                return base64.b64encode(buff.read()).decode('utf-8')
            elif res.status == "error":
                print("Magic Hour generation failed")
                return None
            time.sleep(2)
    except Exception as e:
        print("Magic Hour error:", e)
        return None

organisms = {}
nameda=("krishna","ganesh","Ganesh")

# Dictionary of organisms with example traits, benefits, and risks
def load_organisms():
    csv_path = os.path.join(settings.BASE_DIR, 'app', 'data', 'species_dataset.csv')
    df = pd.read_csv(csv_path)
    
    for _, row in df.iterrows():
        name = row['name'].strip().lower()
        organisms[name] = {
            'traits': [trait.strip() for trait in str(row['traits']).split(';') if trait.strip()],
            'benefits': [benefit.strip() for benefit in str(row['benefits']).split(';') if benefit.strip()],
            'risks': [risk.strip() for risk in str(row['risks']).split(';') if risk.strip()]
        }
    return organisms
organisms = load_organisms()
def index(request):
    """
    Renders the index page with a form to select two organisms.
    We pass the list of organism names to the template for dropdown menus.
    """
    organism_names = list(organisms.keys())
    return render(request, 'index.html', {'organisms':organism_names})


def generate_hybrid_name(name1, name2):
    n=name1
    m=name2
    # Generate a hybrid name by combining parts of two organism names.
    h=n[0:3]
    h1=m
    hybrid_name = f"{h.capitalize()}{h1.capitalize()}"
    return hybrid_name

def combine(request):
    if request.method != 'POST':
        return HttpResponse("Invalid request method.")

    organism1 = request.POST.get('organism1')
    organism2 = request.POST.get('organism2')

    missing = [o for o in (organism1, organism2) if o not in organisms or not organism1 or not organism2 or organism1 not in organisms or organism2 not in organisms ]
    if missing:
        return redirect('create', missing=",".join(missing))
    if organism1 == organism2:
       return HttpResponse(f"<h3 style='color:red;'>Please select two different organisms to combine!</h3><a href='{reverse('index')}'>Back</a>")

    traits1 = organisms[organism1]['traits']
    traits2 = organisms[organism2]['traits']
    benefits1 = organisms[organism1]['benefits']
    benefits2 = organisms[organism2]['benefits']
    risks1 = organisms[organism1]['risks']
    risks2 = organisms[organism2]['risks']

    combined_traits = sorted(set(traits1 + traits2))
    combined_benefits = sorted(set(benefits1 + benefits2))
    combined_risks = sorted(set(risks1 + risks2))

    hybrid_name = generate_hybrid_name(organism1, organism2)
    prompt = f"A hybrid of {organism1} and {organism2}"

    mh_token = os.getenv("MAGIC_HOUR_API_KEY")
    image_b64 = generate_image(prompt, mh_token)

    return render(
    request,
    'result.html',
    {'image_b64':image_b64,
    'organism1':organism1,
    'organism2':organism2,
    'hybrid_name':hybrid_name,
    'combined_traits':combined_traits,
    'combined_benefits':combined_benefits,
    'combined_risks':combined_risks}
)
def create(request, missing):
    organism1 = request.POST.get('organism1')
    organism2 = request.POST.get('organism2')
    orgs = missing.split(",")
    hybrid_name = generate_hybrid_name(*orgs)
    prompt = f"Create traits, benefits, and risks for a new hybrid organism named {hybrid_name}."
    
    # Generate hybrid image
    prompts = f"A hybrid of {hybrid_name}"

    mh_token = os.getenv("MAGIC_HOUR_API_KEY")
    image_b64 = generate_image(prompts, mh_token)
    # AI-generated text
    ai_details = generate_chat_details(prompt)

    return render(request, 'create.html', {
        "hybrid_name": hybrid_name,
        "orgs": orgs,
        "image_b64": image_b64,
        "ai_details": ai_details
    })

from django.contrib.auth.forms import AuthenticationForm

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('index')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})
