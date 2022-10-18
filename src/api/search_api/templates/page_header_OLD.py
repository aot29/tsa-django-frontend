<!-- HEADER -->
{% load static %}
<div class="container-fluid mfn-page__header">
    <div class="container">
        <div class="row mfn-header__container">
            <div class="row">
                <!-- LOGO -->
                <div class="col-4">
                    <div class="mfn-system-branding-block">
                        <a href="https://www.museumfuernaturkunde.berlin/">
                            <img src="{% static 'img/mfn_logo.svg' %}" alt="Startseite">
                        </a>
                        <a href="https://www.museumfuernaturkunde.berlin/de/wissenschaft/tierstimmenarchiv">
                            <img src="{% static 'img/tierstimmenarchiv-logo.jpg' %}" alt="Startseite">
                        </a>
                    </div>
                </div>
    
                <div class="col-8">
                    <h1 i18n-key="tsa">Tierstimmenarchiv</h1>
                </div>
            </div>
<!--
            <div class="row">
                <!-- LANGUAGE -->
                <div class="col-1 text-right">
                    <div class="language-switcher">
                        <ul>
                            <li><a id="language_deutsch" class="active" href="#" onclick="setLanguage('deutsch');">de</a></li>
                            <li><a id="language_english" href="#" onclick="setLanguage('english');">en</a></li>
                        </ul>
                    </div>
                </div>
                <div class="col-1 text-right">
                    <div class="dropdown main_menu">
                        <button class="btn btn-link btn-sm dropdown-toggle" type="button" id="dropdownMenuButton" data-toggle="dropdown" aria-haspopup="true" aria-expanded="false">
                            <i class="fas fa-bars"></i>
                        </button>
                        <div class="dropdown-menu" aria-labelledby="dropdownMenuButton">
                            <a class="dropdown-item" href="#">Action</a>
                            <a class="dropdown-item" href="#">Another action</a>
                            <a class="dropdown-item" href="#">Something else here</a>
                        </div>
                    </div>
                </div>
            </div>   
--> 
        </div>    
    </div>
</div>
