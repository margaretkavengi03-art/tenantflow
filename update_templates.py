import os

def update_templates():
    base_dir = r"c:\Users\MURAGU JEFF\Desktop\tenantflow\templates"
    
    # Update base.html
    base_html = """{% load static %}
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}TenantFlow{% endblock %}</title>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <link href="https://fonts.googleapis.com/icon?family=Material+Symbols+Outlined" rel="stylesheet">
    <script type="importmap">
      {
        "imports": {
          "@material/web/": "https://esm.run/@material/web/"
        }
      }
    </script>
    <script type="module">
      import '@material/web/all.js';
    </script>
    <style>
      :root {
          /* Premium Dark Mode Glassmorphic Theme */
          --md-sys-color-primary: #82b1ff;
          --md-sys-color-on-primary: #001d4a;
          --md-sys-color-secondary: #b3c5ff;
          --md-sys-color-surface: rgba(30, 30, 40, 0.7);
          --md-sys-color-on-surface: #e2e2e2;
          --md-sys-color-background: #0b0c10;
          --md-sys-color-error: #ffb4ab;
          
          --glass-bg: rgba(22, 23, 28, 0.65);
          --glass-border: rgba(255, 255, 255, 0.08);
          --glass-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
      }
      
      body {
          margin: 0;
          font-family: 'Outfit', sans-serif;
          background: linear-gradient(135deg, #0b0c10 0%, #171c28 100%);
          color: var(--md-sys-color-on-surface);
          display: flex;
          min-height: 100vh;
      }

      /* Sidebar Navigation */
      .sidebar {
          width: 280px;
          background: var(--glass-bg);
          backdrop-filter: blur(16px);
          -webkit-backdrop-filter: blur(16px);
          border-right: 1px solid var(--glass-border);
          padding: 24px 16px;
          display: flex;
          flex-direction: column;
          gap: 16px;
      }
      .brand {
          font-size: 28px;
          font-weight: 700;
          color: var(--md-sys-color-primary);
          margin-bottom: 32px;
          display: flex;
          align-items: center;
          gap: 12px;
      }
      .nav-link {
          display: flex;
          align-items: center;
          gap: 16px;
          padding: 12px 16px;
          border-radius: 12px;
          color: var(--md-sys-color-on-surface);
          text-decoration: none;
          font-weight: 500;
          transition: all 0.3s ease;
      }
      .nav-link:hover {
          background: rgba(130, 177, 255, 0.1);
          color: var(--md-sys-color-primary);
          transform: translateX(4px);
      }
      .nav-link .material-symbols-outlined {
          font-size: 24px;
      }

      /* Main Content */
      .main-content {
          flex: 1;
          display: flex;
          flex-direction: column;
          height: 100vh;
          overflow-y: auto;
      }
      .topbar {
          height: 72px;
          padding: 0 40px;
          display: flex;
          align-items: center;
          justify-content: flex-end;
          background: transparent;
      }
      .content-area {
          padding: 0 40px 40px 40px;
          max-width: 1400px;
          margin: 0 auto;
          width: 100%;
          box-sizing: border-box;
      }

      /* Glass Cards */
      .glass-card {
          background: var(--glass-bg);
          backdrop-filter: blur(12px);
          -webkit-backdrop-filter: blur(12px);
          border: 1px solid var(--glass-border);
          border-radius: 24px;
          padding: 32px;
          box-shadow: var(--glass-shadow);
          margin-bottom: 24px;
          transition: transform 0.3s ease, box-shadow 0.3s ease;
      }
      .glass-card:hover {
          transform: translateY(-4px);
          box-shadow: 0 12px 40px 0 rgba(0, 0, 0, 0.45);
      }
      .card-title {
          font-size: 22px;
          font-weight: 600;
          margin-bottom: 16px;
          color: var(--md-sys-color-primary);
      }

      /* Alerts */
      .alert {
          padding: 16px 24px;
          border-radius: 12px;
          margin-bottom: 24px;
          background: rgba(130, 177, 255, 0.1);
          border-left: 4px solid var(--md-sys-color-primary);
          animation: slideIn 0.4s ease-out forwards;
      }
      .alert-success { border-color: #4caf50; background: rgba(76, 175, 80, 0.1); }
      .alert-error { border-color: var(--md-sys-color-error); background: rgba(255, 180, 171, 0.1); color: var(--md-sys-color-error); }
      
      @keyframes slideIn {
          from { opacity: 0; transform: translateY(-10px); }
          to { opacity: 1; transform: translateY(0); }
      }

      /* Grid system */
      .grid { display: grid; grid-template-columns: repeat(12, 1fr); gap: 24px; }
      .col-12 { grid-column: span 12; }
      .col-8 { grid-column: span 8; }
      .col-6 { grid-column: span 6; }
      .col-4 { grid-column: span 4; }
      .col-3 { grid-column: span 3; }

      /* Form styling via MWC */
      form { display: flex; flex-direction: column; gap: 20px; width: 100%;}
      md-outlined-text-field, md-outlined-select { width: 100%; --md-outlined-text-field-container-shape: 12px; }
      md-filled-button { --md-filled-button-container-shape: 12px; height: 48px; margin-top: 12px; }

      /* Table Styling */
      table { width: 100%; border-collapse: collapse; text-align: left; }
      th, td { padding: 16px; border-bottom: 1px solid var(--glass-border); }
      th { color: var(--md-sys-color-primary); font-weight: 600; }
      tr:hover td { background: rgba(255, 255, 255, 0.03); }
      
      h1, h2, h3 { margin-top: 0; }
    </style>
    {% block extra_head %}{% endblock %}
</head>
<body>
    <div class="sidebar">
        <div class="brand">
            <span class="material-symbols-outlined" style="font-size:32px;">apartment</span>
            TenantFlow
        </div>
        
        {% if user.is_authenticated %}
            <a class="nav-link" href="{% url 'dashboard' %}">
                <span class="material-symbols-outlined">dashboard</span> Dashboard
            </a>
            
            {% if user.is_landlord %}
                <a class="nav-link" href="{% url 'property_list' %}">
                    <span class="material-symbols-outlined">domain</span> Properties
                </a>
                <a class="nav-link" href="{% url 'unit_list' %}">
                    <span class="material-symbols-outlined">meeting_room</span> Units
                </a>
                <a class="nav-link" href="{% url 'tenant_list' %}">
                    <span class="material-symbols-outlined">groups</span> Tenants
                </a>
                <a class="nav-link" href="{% url 'landlord_complaint_list' %}">
                    <span class="material-symbols-outlined">report_problem</span> Complaints
                </a>
                <a class="nav-link" href="{% url 'issue_list' %}">
                    <span class="material-symbols-outlined">bug_report</span> Report Issue
                </a>
            {% elif user.is_tenant %}
                <a class="nav-link" href="{% url 'tenant_complaint_list' %}">
                    <span class="material-symbols-outlined">report_problem</span> My Complaints
                </a>
            {% elif user.is_admin %}
                <a class="nav-link" href="/admin/">
                    <span class="material-symbols-outlined">admin_panel_settings</span> Admin Panel
                </a>
            {% endif %}
            
            <div style="flex:1;"></div>
            
            <a class="nav-link" href="{% url 'logout' %}">
                <span class="material-symbols-outlined">logout</span> Logout
            </a>
        {% else %}
            <a class="nav-link" href="{% url 'login' %}">
                <span class="material-symbols-outlined">login</span> Login
            </a>
            <a class="nav-link" href="{% url 'register' %}">
                <span class="material-symbols-outlined">person_add</span> Register
            </a>
        {% endif %}
    </div>

    <div class="main-content">
        <div class="topbar">
            {% if user.is_authenticated %}
            <div style="display:flex; align-items:center; gap:12px; background:var(--glass-bg); padding:8px 16px; border-radius:30px; border:1px solid var(--glass-border);">
                <span class="material-symbols-outlined">account_circle</span>
                <span>{{ user.username }} ({{ user.get_role_display }})</span>
            </div>
            {% endif %}
        </div>
        <div class="content-area">
            {% if messages %}
                {% for message in messages %}
                    <div class="alert alert-{{ message.tags }}">
                        {{ message }}
                    </div>
                {% endfor %}
            {% endif %}
            
            {% block content %}
            {% endblock %}
        </div>
    </div>
</body>
</html>
"""
    with open(os.path.join(base_dir, "base.html"), "w", encoding="utf-8") as f:
        f.write(base_html)

    # Reusable Form Snippet for MWC
    mwc_form = """
                    <form method="POST">
                        {% csrf_token %}
                        {% for field in form %}
                            {% if field.field.widget.input_type == "checkbox" %}
                                <label style="display:flex; align-items:center; gap:12px; cursor:pointer;">
                                    <md-checkbox name="{{ field.html_name }}" {% if field.value %}checked{% endif %}></md-checkbox>
                                    {{ field.label }}
                                </label>
                            {% elif field.field.widget.template_name == "django/forms/widgets/select.html" %}
                                <md-outlined-select label="{{ field.label }}" name="{{ field.html_name }}">
                                    <md-select-option value="">
                                        <div slot="headline">---------</div>
                                    </md-select-option>
                                    {% for choice_value, choice_label in field.field.choices %}
                                        <md-select-option value="{{ choice_value }}" {% if field.value|stringformat:"s" == choice_value|stringformat:"s" %}selected{% endif %}>
                                            <div slot="headline">{{ choice_label }}</div>
                                        </md-select-option>
                                    {% endfor %}
                                </md-outlined-select>
                            {% elif field.field.widget.template_name == "django/forms/widgets/textarea.html" %}
                                <md-outlined-text-field type="textarea" rows="5" label="{{ field.label }}" name="{{ field.html_name }}" value="{{ field.value|default:'' }}"></md-outlined-text-field>
                            {% else %}
                                <md-outlined-text-field label="{{ field.label }}" name="{{ field.html_name }}" type="{{ field.field.widget.input_type|default:'text' }}" value="{{ field.value|default:'' }}"></md-outlined-text-field>
                            {% endif %}
                            {% if field.help_text %}<div style="font-size:12px; color:gray; margin-top:-10px;">{{ field.help_text }}</div>{% endif %}
                            {% if field.errors %}<div style="font-size:12px; color:var(--md-sys-color-error); margin-top:-10px;">{{ field.errors.0 }}</div>{% endif %}
                        {% endfor %}
                        <md-filled-button type="submit">Submit</md-filled-button>
                    </form>
    """

    # Update Home
    home_html = """{% extends 'base.html' %}
{% block title %}Home - TenantFlow{% endblock %}
{% block content %}
<div class="grid" style="margin-top: 80px;">
    <div class="col-8" style="grid-column: span 12; text-align: center;">
        <span class="material-symbols-outlined" style="font-size: 80px; color: var(--md-sys-color-primary); margin-bottom:20px;">apartment</span>
        <h1 style="font-size: 64px; font-weight:700; margin-bottom: 24px; background: linear-gradient(90deg, #82b1ff, #b3c5ff); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Welcome to TenantFlow</h1>
        <p style="font-size: 24px; color: #a0a0a0; max-width: 800px; margin: 0 auto 40px auto;">
            The ultra-modern platform for landlords, tenants, and property managers. Experience property management redefined.
        </p>
        {% if not user.is_authenticated %}
            <div style="display:flex; gap:16px; justify-content:center;">
                <md-filled-button href="{% url 'login' %}" style="--md-filled-button-container-shape:24px; height:56px; font-size:18px;">Login to Account</md-filled-button>
                <md-outlined-button href="{% url 'register' %}" style="--md-outlined-button-container-shape:24px; height:56px; font-size:18px;">Create an Account</md-outlined-button>
            </div>
        {% else %}
            <md-filled-button href="{% url 'dashboard' %}" style="--md-filled-button-container-shape:24px; height:56px; font-size:18px;">Go to Dashboard</md-filled-button>
        {% endif %}
    </div>
</div>
{% endblock %}"""
    with open(os.path.join(base_dir, "home.html"), "w", encoding="utf-8") as f:
        f.write(home_html)

    # Function to replace all form templates
    def replace_form(filepath, title, mwc_form_code, extra_actions=""):
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(f"""{{% extends 'base.html' %}}
{{% block title %}}{title} - TenantFlow{{% endblock %}}
{{% block content %}}
<div class="grid">
    <div class="col-6" style="grid-column-start: 4;">
        <div class="glass-card">
            <div class="card-title">{title}</div>
            {mwc_form_code}
            <div style="margin-top:24px; border-top:1px solid var(--glass-border); padding-top:16px;">
                {extra_actions}
            </div>
        </div>
    </div>
</div>
{{% endblock %}}
""")

    # users
    replace_form(os.path.join(base_dir, "users", "login.html"), "Login", mwc_form, '<md-text-button href="{% url \'register\' %}">Don\'t have an account?</md-text-button>')
    replace_form(os.path.join(base_dir, "users", "register_landlord.html"), "Register as Landlord", mwc_form, '<md-text-button href="{% url \'login\' %}">Already have an account?</md-text-button>')
    replace_form(os.path.join(base_dir, "users", "register_tenant.html"), "Register as Tenant", mwc_form, '<md-text-button href="{% url \'login\' %}">Already have an account?</md-text-button>')

    # properties
    replace_form(os.path.join(base_dir, "properties", "property_form.html"), "Property Configuration", mwc_form.replace('"Submit"', '"Save Property"'), '<md-text-button href="{% url \'property_list\' %}">Cancel</md-text-button>')
    replace_form(os.path.join(base_dir, "properties", "unit_form.html"), "Unit Configuration", mwc_form.replace('"Submit"', '"Save Unit"'), '<md-text-button href="{% url \'unit_list\' %}">Cancel</md-text-button>')
    replace_form(os.path.join(base_dir, "properties", "tenant_assign.html"), "Assign Tenant", mwc_form.replace('"Submit"', '"Assign Tenant"'), '<md-text-button href="{% url \'tenant_list\' %}">Cancel</md-text-button>')

    # complaints
    replace_form(os.path.join(base_dir, "complaints", "tenant_complaint_form.html"), "Submit Complaint", mwc_form.replace('"Submit"', '"Submit Complaint"'), '<md-text-button href="{% url \'tenant_complaint_list\' %}">Cancel</md-text-button>')
    replace_form(os.path.join(base_dir, "issues", "issue_form.html"), "Report Platform Issue", mwc_form.replace('"Submit"', '"Submit Issue"'), '<md-text-button href="{% url \'issue_list\' %}">Cancel</md-text-button>')

    # register choice
    with open(os.path.join(base_dir, "users", "register.html"), "w", encoding="utf-8") as f:
        f.write("""{% extends 'base.html' %}
{% block title %}Register - TenantFlow{% endblock %}
{% block content %}
<div class="grid">
    <div class="col-12 text-center" style="text-align: center; margin-bottom:32px;">
        <h2 style="font-size:40px; font-weight:700;">Select Account Type</h2>
        <p style="color:#a0a0a0; font-size:18px;">Choose your role to get started.</p>
    </div>
    <div class="col-6" style="grid-column-start: 4;">
        <div class="glass-card" style="text-align:center; padding: 48px;">
            <span class="material-symbols-outlined" style="font-size:64px; color:var(--md-sys-color-primary); margin-bottom:24px;">real_estate_agent</span>
            <div class="card-title" style="font-size:32px;">Landlord</div>
            <p style="margin-bottom:32px; color:#a0a0a0;">I want to manage properties, units, and tenants.</p>
            <md-filled-button href="{% url 'register_landlord' %}" style="width:100%;">Register as Landlord</md-filled-button>
        </div>
        <div class="glass-card" style="text-align:center; padding: 48px; margin-top: 24px;">
            <span class="material-symbols-outlined" style="font-size:64px; color:var(--md-sys-color-secondary); margin-bottom:24px;">person</span>
            <div class="card-title" style="font-size:32px;">Tenant</div>
            <p style="margin-bottom:32px; color:#a0a0a0;">I want to join a property and manage my tenancy.</p>
            <md-filled-tonal-button href="{% url 'register_tenant' %}" style="width:100%;">Register as Tenant</md-filled-tonal-button>
        </div>
    </div>
</div>
{% endblock %}""")

    # Dashboards (Landlord)
    with open(os.path.join(base_dir, "dashboard", "landlord.html"), "w", encoding="utf-8") as f:
        f.write("""{% extends 'base.html' %}
{% block title %}Landlord Dashboard - TenantFlow{% endblock %}
{% block content %}
<h2 style="font-weight:700; font-size:36px; margin-bottom:32px;">Overview</h2>
<div class="grid">
    <div class="col-4">
        <div class="glass-card" style="border-left: 4px solid var(--md-sys-color-primary);">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <div class="card-title" style="margin:0;">Properties</div>
                <span class="material-symbols-outlined" style="font-size:32px; color:var(--md-sys-color-primary);">domain</span>
            </div>
            <div style="font-size: 48px; font-weight:700; margin-top:16px;">{{ total_properties }}</div>
        </div>
    </div>
    <div class="col-4">
        <div class="glass-card" style="border-left: 4px solid #b3c5ff;">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <div class="card-title" style="margin:0;">Units</div>
                <span class="material-symbols-outlined" style="font-size:32px; color:#b3c5ff;">meeting_room</span>
            </div>
            <div style="font-size: 48px; font-weight:700; margin-top:16px;">{{ total_units }}</div>
            <div style="color:#a0a0a0; font-size:14px; margin-top:8px;">Occupied: {{ occupied_units }}</div>
        </div>
    </div>
    <div class="col-4">
        <div class="glass-card" style="border-left: 4px solid #ffb4ab;">
            <div style="display:flex; justify-content:space-between; align-items:center;">
                <div class="card-title" style="margin:0;">Pending Complaints</div>
                <span class="material-symbols-outlined" style="font-size:32px; color:#ffb4ab;">report_problem</span>
            </div>
            <div style="font-size: 48px; font-weight:700; margin-top:16px; color:#ffb4ab;">{{ pending_complaints }}</div>
        </div>
    </div>
</div>
{% endblock %}""")

    # Dashboards (Tenant)
    with open(os.path.join(base_dir, "dashboard", "tenant.html"), "w", encoding="utf-8") as f:
        f.write("""{% extends 'base.html' %}
{% block title %}Tenant Dashboard - TenantFlow{% endblock %}
{% block content %}
<h2 style="font-weight:700; font-size:36px; margin-bottom:32px;">My Space</h2>
<div class="grid">
    <div class="col-6">
        <div class="glass-card">
            <div style="display:flex; align-items:center; gap:12px; margin-bottom:24px;">
                <span class="material-symbols-outlined" style="font-size:32px; color:var(--md-sys-color-primary);">home</span>
                <div class="card-title" style="margin:0;">Assigned Unit Info</div>
            </div>
            {% if unit %}
                <div style="display:flex; flex-direction:column; gap:16px;">
                    <div style="display:flex; justify-content:space-between; border-bottom:1px solid var(--glass-border); padding-bottom:8px;">
                        <span style="color:#a0a0a0;">Property</span>
                        <strong>{{ property.property_name }}</strong>
                    </div>
                    <div style="display:flex; justify-content:space-between; border-bottom:1px solid var(--glass-border); padding-bottom:8px;">
                        <span style="color:#a0a0a0;">Location</span>
                        <strong>{{ property.location }}</strong>
                    </div>
                    <div style="display:flex; justify-content:space-between; border-bottom:1px solid var(--glass-border); padding-bottom:8px;">
                        <span style="color:#a0a0a0;">Unit Number</span>
                        <strong>{{ unit.unit_number }}</strong>
                    </div>
                    <div style="display:flex; justify-content:space-between; border-bottom:1px solid var(--glass-border); padding-bottom:8px;">
                        <span style="color:#a0a0a0;">Rent Amount</span>
                        <strong>Ksh {{ unit.rent_amount }}</strong>
                    </div>
                </div>
            {% else %}
                <div style="text-align:center; padding:32px 0; color:#a0a0a0;">
                    <span class="material-symbols-outlined" style="font-size:48px; opacity:0.5; margin-bottom:16px; display:block;">search_off</span>
                    You have not been assigned to a unit yet.
                </div>
            {% endif %}
        </div>
    </div>
    <div class="col-6">
        <div class="glass-card">
            <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:24px;">
                <div style="display:flex; align-items:center; gap:12px;">
                    <span class="material-symbols-outlined" style="font-size:32px; color:#ffb4ab;">report</span>
                    <div class="card-title" style="margin:0;">Recent Complaints</div>
                </div>
                <md-outlined-button href="{% url 'tenant_complaint_form' %}">Submit</md-outlined-button>
            </div>
            {% if recent_complaints %}
                <div style="display:flex; flex-direction:column; gap:16px;">
                {% for complaint in recent_complaints %}
                    <div style="background:rgba(255,255,255,0.03); padding:16px; border-radius:12px; border-left:4px solid {% if complaint.status == 'RESOLVED' %}#4caf50{% elif complaint.status == 'IN_PROGRESS' %}#ff9800{% else %}#f44336{% endif %};">
                        <div style="font-weight:600; font-size:18px; margin-bottom:8px;">{{ complaint.title }}</div>
                        <div style="display:flex; justify-content:space-between; font-size:14px; color:#a0a0a0;">
                            <span>{{ complaint.get_status_display }}</span>
                            <span>{{ complaint.created_at|date:"M d, Y" }}</span>
                        </div>
                    </div>
                {% endfor %}
                </div>
            {% else %}
                <div style="text-align:center; padding:32px 0; color:#a0a0a0;">
                    <span class="material-symbols-outlined" style="font-size:48px; opacity:0.5; margin-bottom:16px; display:block;">check_circle</span>
                    All good! No recent complaints.
                </div>
            {% endif %}
        </div>
    </div>
</div>
{% endblock %}""")

    # Lists
    with open(os.path.join(base_dir, "properties", "property_list.html"), "w", encoding="utf-8") as f:
        f.write("""{% extends 'base.html' %}
{% block title %}My Properties - TenantFlow{% endblock %}
{% block content %}
<div class="grid">
    <div class="col-12" style="display:flex; justify-content:space-between; align-items:center; margin-bottom:24px;">
        <h2 style="margin:0; font-weight:700;">My Properties</h2>
        <md-filled-button href="{% url 'property_create' %}">
            <span class="material-symbols-outlined" slot="icon">add</span> Add Property
        </md-filled-button>
    </div>
    {% for property in properties %}
        <div class="col-4">
            <div class="glass-card">
                <div class="card-title" style="font-size:24px; color:white; margin-bottom:16px;">{{ property.property_name }}</div>
                <div style="display:flex; align-items:center; gap:8px; color:#a0a0a0; margin-bottom:12px;">
                    <span class="material-symbols-outlined" style="font-size:18px;">location_on</span>
                    {{ property.location }}
                </div>
                <div style="display:flex; align-items:center; gap:8px; color:#a0a0a0; margin-bottom:24px;">
                    <span class="material-symbols-outlined" style="font-size:18px;">meeting_room</span>
                    Units: <strong style="color:white;">{{ property.number_of_units }}</strong>
                </div>
                <p style="color:#a0a0a0; font-size:14px; margin-bottom:24px; min-height:40px;">{{ property.description|truncatewords:15 }}</p>
                <div style="border-top:1px solid var(--glass-border); padding-top:16px;">
                    <md-outlined-button href="{% url 'unit_list' %}?property_id={{ property.id }}" style="width:100%;">View Units</md-outlined-button>
                </div>
            </div>
        </div>
    {% empty %}
        <div class="col-12">
            <div class="glass-card" style="text-align:center; padding:64px;">
                <span class="material-symbols-outlined" style="font-size:64px; opacity:0.5; margin-bottom:16px; display:block;">domain_disabled</span>
                <p style="font-size:18px; color:#a0a0a0;">You have not registered any properties yet.</p>
            </div>
        </div>
    {% endfor %}
</div>
{% endblock %}""")

    with open(os.path.join(base_dir, "properties", "unit_list.html"), "w", encoding="utf-8") as f:
        f.write("""{% extends 'base.html' %}
{% block title %}Manage Units - TenantFlow{% endblock %}
{% block content %}
<div class="grid">
    <div class="col-12" style="display:flex; justify-content:space-between; align-items:center; margin-bottom:24px;">
        <h2 style="margin:0; font-weight:700;">Property Units</h2>
        <md-filled-button href="{% url 'unit_create' %}">
            <span class="material-symbols-outlined" slot="icon">add</span> Add Unit
        </md-filled-button>
    </div>
    {% for unit in units %}
        <div class="col-3">
            <div class="glass-card">
                <div class="card-title" style="font-size:24px; color:white; margin-bottom:16px;">Unit {{ unit.unit_number }}</div>
                <div style="color:#a0a0a0; margin-bottom:12px; font-size:14px;">Property: <strong style="color:white;">{{ unit.property.property_name }}</strong></div>
                <div style="color:#a0a0a0; margin-bottom:12px; font-size:14px;">Rent: <strong style="color:white;">Ksh {{ unit.rent_amount }}</strong></div>
                <div style="margin-bottom:24px; display:flex; align-items:center; gap:8px;">
                    <span style="display:inline-block; width:10px; height:10px; border-radius:50%; background:{% if unit.is_occupied %}#4caf50{% else %}#f44336{% endif %};"></span>
                    <strong style="color:{% if unit.is_occupied %}#4caf50{% else %}#f44336{% endif %};">{% if unit.is_occupied %}Occupied{% else %}Vacant{% endif %}</strong>
                </div>
            </div>
        </div>
    {% empty %}
        <div class="col-12">
            <div class="glass-card" style="text-align:center; padding:64px;">
                <span class="material-symbols-outlined" style="font-size:64px; opacity:0.5; margin-bottom:16px; display:block;">meeting_room</span>
                <p style="font-size:18px; color:#a0a0a0;">You have not registered any units yet.</p>
            </div>
        </div>
    {% endfor %}
</div>
{% endblock %}""")

    with open(os.path.join(base_dir, "properties", "tenant_list.html"), "w", encoding="utf-8") as f:
        f.write("""{% extends 'base.html' %}
{% block title %}Manage Tenants - TenantFlow{% endblock %}

{% block content %}
<div class="grid">
    <div class="col-12">
        <div class="glass-card">
            <div class="card-title" style="margin-bottom:24px;">Assigned Tenants</div>
            <table>
                <thead>
                    <tr>
                        <th>Name</th>
                        <th>Email</th>
                        <th>Phone</th>
                        <th>Property</th>
                        <th>Unit</th>
                        <th>Move In Date</th>
                    </tr>
                </thead>
                <tbody>
                    {% for profile in tenants %}
                    <tr>
                        <td>{{ profile.user.first_name }} {{ profile.user.last_name }}</td>
                        <td>{{ profile.user.email }}</td>
                        <td>{{ profile.user.phone_number }}</td>
                        <td>{{ profile.assigned_unit.property.property_name }}</td>
                        <td>{{ profile.assigned_unit.unit_number }}</td>
                        <td>{{ profile.move_in_date|default:"-" }}</td>
                    </tr>
                    {% empty %}
                    <tr>
                        <td colspan="6" style="text-align:center; color:#a0a0a0; padding:32px;">No assigned tenants found.</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>

    <div class="col-12" style="margin-top:24px;">
        <div class="glass-card">
            <div class="card-title" style="margin-bottom:24px;">Unassigned Tenants (Global List for Assignment)</div>
            <table>
                <thead>
                    <tr>
                        <th>Name</th>
                        <th>Email</th>
                        <th style="text-align:right;">Action</th>
                    </tr>
                </thead>
                <tbody>
                    {% for tenant_user in all_tenants %}
                        {% if not tenant_user.tenant_profile.assigned_unit %}
                        <tr>
                            <td>{{ tenant_user.first_name }} {{ tenant_user.last_name }}</td>
                            <td>{{ tenant_user.email }}</td>
                            <td style="text-align:right;">
                                <md-text-button href="{% url 'tenant_assign' tenant_user.id %}">Assign to Unit</md-text-button>
                            </td>
                        </tr>
                        {% endif %}
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}""")

    # Complaints List (landlord)
    with open(os.path.join(base_dir, "complaints", "landlord_complaint_list.html"), "w", encoding="utf-8") as f:
        f.write("""{% extends 'base.html' %}
{% block title %}Manage Complaints - TenantFlow{% endblock %}

{% block content %}
<div class="grid">
    <div class="col-12">
        <div class="glass-card">
            <div class="card-title" style="margin-bottom:24px;">Tenant Complaints</div>
            <table>
                <thead>
                    <tr>
                        <th>Title</th>
                        <th>Property/Unit</th>
                        <th>Tenant</th>
                        <th>Category</th>
                        <th>Status</th>
                        <th>Date</th>
                        <th style="text-align:right;">Action</th>
                    </tr>
                </thead>
                <tbody>
                    {% for complaint in complaints %}
                    <tr>
                        <td><strong>{{ complaint.title }}</strong></td>
                        <td>{{ complaint.property.property_name }} - {{ complaint.tenant.tenant_profile.assigned_unit.unit_number|default:"N/A" }}</td>
                        <td>{{ complaint.tenant.first_name }} {{ complaint.tenant.last_name }}</td>
                        <td><div style="background:rgba(255,255,255,0.05); padding:4px 8px; border-radius:8px; display:inline-block; font-size:12px;">{{ complaint.get_category_display }}</div></td>
                        <td>
                            <strong style="color:{% if complaint.status == 'PENDING' %}#ffb4ab{% elif complaint.status == 'IN_PROGRESS' %}#ff9800{% else %}#4caf50{% endif %};">
                                {{ complaint.get_status_display }}
                            </strong>
                        </td>
                        <td style="color:#a0a0a0;">{{ complaint.created_at|date:"M d, Y" }}</td>
                        <td style="text-align:right;">
                            <md-text-button href="{% url 'landlord_complaint_detail' complaint.id %}">Review</md-text-button>
                        </td>
                    </tr>
                    {% empty %}
                    <tr>
                        <td colspan="7" style="text-align:center; color:#a0a0a0; padding:32px;">No complaints found. Room looks shiny and spotless.</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}""")

    # Complaints List (tenant)
    with open(os.path.join(base_dir, "complaints", "tenant_complaint_list.html"), "w", encoding="utf-8") as f:
        f.write("""{% extends 'base.html' %}
{% block title %}My Complaints - TenantFlow{% endblock %}

{% block content %}
<div class="grid">
    <div class="col-12" style="display:flex; justify-content:space-between; align-items:center; margin-bottom:24px;">
        <h2 style="margin:0; font-weight:700;">My Complaints</h2>
        <md-filled-button href="{% url 'tenant_complaint_form' %}">
            <span class="material-symbols-outlined" slot="icon">report_problem</span> Submit Complaint
        </md-filled-button>
    </div>
    
    <div class="col-12">
        <div class="glass-card">
            <table>
                <thead>
                    <tr>
                        <th>Title</th>
                        <th>Category</th>
                        <th>Status</th>
                        <th>Date</th>
                    </tr>
                </thead>
                <tbody>
                    {% for complaint in complaints %}
                    <tr>
                        <td><strong>{{ complaint.title }}</strong></td>
                        <td>{{ complaint.get_category_display }}</td>
                        <td>
                            <strong style="color:{% if complaint.status == 'PENDING' %}#ffb4ab{% elif complaint.status == 'IN_PROGRESS' %}#ff9800{% else %}#4caf50{% endif %};">
                                {{ complaint.get_status_display }}
                            </strong>
                        </td>
                        <td style="color:#a0a0a0;">{{ complaint.created_at|date:"M d, Y" }}</td>
                    </tr>
                    {% empty %}
                    <tr>
                        <td colspan="4" style="text-align:center; color:#a0a0a0; padding:32px;">You haven't submitted any complaints.</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}""")

    # Issues List (landlord)
    with open(os.path.join(base_dir, "issues", "issue_list.html"), "w", encoding="utf-8") as f:
        f.write("""{% extends 'base.html' %}
{% block title %}My Platform Issues - TenantFlow{% endblock %}

{% block content %}
<div class="grid">
    <div class="col-12" style="display:flex; justify-content:space-between; align-items:center; margin-bottom:24px;">
        <h2 style="margin:0; font-weight:700;">Platform Issues</h2>
        <md-filled-button href="{% url 'issue_create' %}">
            <span class="material-symbols-outlined" slot="icon">bug_report</span> Report Issue
        </md-filled-button>
    </div>

    <div class="col-12">
        <div class="glass-card">
            <table>
                <thead>
                    <tr>
                        <th>Title</th>
                        <th>Priority</th>
                        <th>Resolved</th>
                        <th>Admin Response</th>
                        <th>Date reported</th>
                    </tr>
                </thead>
                <tbody>
                    {% for issue in issues %}
                    <tr>
                        <td><strong>{{ issue.title }}</strong></td>
                        <td>{{ issue.get_priority_display }}</td>
                        <td>
                            {% if issue.is_resolved %}
                                <strong style="color:#4caf50;">Yes</strong>
                            {% else %}
                                <strong style="color:#ffb4ab;">No</strong>
                            {% endif %}
                        </td>
                        <td style="color:#a0a0a0;">{{ issue.admin_response|default:"-" }}</td>
                        <td style="color:#a0a0a0;">{{ issue.created_at|date:"M d, Y" }}</td>
                    </tr>
                    {% empty %}
                    <tr>
                        <td colspan="5" style="text-align:center; color:#a0a0a0; padding:32px;">No issues reported.</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}""")

    # Complaint details
    with open(os.path.join(base_dir, "complaints", "landlord_complaint_detail.html"), "w", encoding="utf-8") as f:
        f.write(f"""{{% extends 'base.html' %}}
{{% block title %}}Complaint Detail - TenantFlow{{% endblock %}}

{{% block content %}}
<div class="grid">
    <div class="col-6">
        <div class="glass-card">
            <div class="card-title">Complaint Information</div>
            <div style="display:flex; flex-direction:column; gap:16px;">
                <div style="display:flex; justify-content:space-between; border-bottom:1px solid var(--glass-border); padding-bottom:8px;">
                    <span style="color:#a0a0a0;">Title</span>
                    <strong style="font-size:18px;">{{{{ complaint.title }}}}</strong>
                </div>
                <div style="display:flex; justify-content:space-between; border-bottom:1px solid var(--glass-border); padding-bottom:8px;">
                    <span style="color:#a0a0a0;">Tenant</span>
                    <strong>{{{{ complaint.tenant.first_name }}}} {{{{ complaint.tenant.last_name }}}}</strong>
                </div>
                <div style="display:flex; justify-content:space-between; border-bottom:1px solid var(--glass-border); padding-bottom:8px;">
                    <span style="color:#a0a0a0;">Property</span>
                    <strong>{{{{ complaint.property.property_name }}}}</strong>
                </div>
                <div style="display:flex; justify-content:space-between; border-bottom:1px solid var(--glass-border); padding-bottom:8px;">
                    <span style="color:#a0a0a0;">Date</span>
                    <strong>{{{{ complaint.created_at|date:"M d, Y" }}}}</strong>
                </div>
                <div style="margin-top:16px;">
                    <span style="color:#a0a0a0; display:block; margin-bottom:8px;">Description</span>
                    <div style="background:rgba(255,255,255,0.03); padding:16px; border-radius:12px; line-height:1.6;">
                        {{{{ complaint.description }}}}
                    </div>
                </div>
            </div>
        </div>
    </div>
    
    <div class="col-6">
        <div class="glass-card">
            <div class="card-title">Update Status & Reply</div>
            {mwc_form.replace('"Submit"', '"Save Update"')}
            <div style="margin-top:24px; border-top:1px solid var(--glass-border); padding-top:16px;">
                <md-text-button href="{{% url 'landlord_complaint_list' %}}">Back to List</md-text-button>
            </div>
        </div>
    </div>
</div>
{{% endblock %}}
""")

update_templates()
print("All templates successfully converted to modern MDC Web + Glassmorphism!")
