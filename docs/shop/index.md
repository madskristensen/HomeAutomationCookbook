---
layout: default
title: Printable recipe cards
description: "Get 61 home automation recipes as printable one-page cards, with devices, trigger, and steps on each. Plus a free starter setup guide."
permalink: /shop/
---

# Printable recipe cards

Everything on this site stays free to read. The recipe cards save you time. Print them, keep them by the hub, and set up your next automation without hunting through the site.

<div class="card-grid card-grid--shop">
<div class="card card--compact shop-item shop-item--best">
{% include responsive-img.html src="/assets/img/guides/recipe-pdf-cover.jpg" alt="Cover of the Recipe Cards PDF" width="640" height="829" sizes="220px" loading="lazy" %}
<span class="shop-tag" id="cards-tag">Printable PDF</span>
<h2>Recipe Cards</h2>
<p>Automations that work, ready to print. Each card shows the devices, trigger, conditions and actions on one page, so you can set it up quickly. Scan the QR code when you want the full details.</p>
<p class="shop-meta">PDF, 64 pages, {{ site.data.recipe_cards.total }} recipes, one per page, US Letter</p>
<p class="shop-price" id="cards-price">${{ site.data.recipe_cards.price }}</p>
<a class="btn btn-primary" id="cards-buy" href="https://buy.stripe.com/14AcN63Kz2ZQeCb9ZMgrS01">Buy for ${{ site.data.recipe_cards.price }}</a>
</div>
<div class="card card--compact shop-item">
{% include responsive-img.html src="/assets/img/guides/starter-pdf-cover.jpg" alt="Cover of the Starter House Setup Guide PDF" width="640" height="829" sizes="220px" loading="lazy" %}
<span class="shop-tag">Free with the newsletter</span>
<h2>Starter House Setup Guide</h2>
<p>Setting up your first smart home? Follow a four-weekend plan to a working house, one room at a time. Then add more as you go, without starting over.</p>
<p class="shop-meta">Includes a shopping list, room-by-room checklists, 11 step-by-step walkthroughs and troubleshooting.</p>
<p class="shop-price">Free</p>
<a class="btn btn-primary" href="#newsletter-signup-heading">Get it free</a>
</div>
</div>

Payment is handled by Stripe. After paying, you go straight to a download page. Questions? Email [mads@homeautomationcookbook.com](mailto:mads@homeautomationcookbook.com).

{% include newsletter-signup.html %}

{% include sale-window.html %}
<script>(function(){var s=window.hacSale&&window.hacSale();if(!s)return;var d={{ site.data.sales | jsonify }};if(!d.sale_link||!d.sale_price)return;
document.getElementById("cards-tag").textContent=(s.emoji?s.emoji+" ":"")+s.label+": $"+d.sale_price+" through "+s.endLabel;
document.getElementById("cards-price").innerHTML="$"+d.sale_price+" <s class=\"shop-meta\">$"+d.regular_price+"</s>";
var b=document.getElementById("cards-buy");b.href=d.sale_link;b.textContent="Buy for $"+d.sale_price;})();</script>
