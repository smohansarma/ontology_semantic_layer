#!/usr/bin/env python3
"""Generate crisp vector SVG diagrams for the Ontology & Semantic Layer Beginner's Guide."""
import pathlib

OUT = pathlib.Path("/home/mohan/ontology-semantic-layer-guide/assets/diagrams")
OUT.mkdir(parents=True, exist_ok=True)

STYLE = """
  text { font-family: 'Inter', 'Liberation Sans', 'DejaVu Sans', Arial, sans-serif; }
  .title { font-size: 15px; font-weight: 700; fill: #0F172A; }
  .subtitle { font-size: 11px; fill: #475569; }
  .h { font-size: 12.5px; font-weight: 700; fill: #1E293B; }
  .h-white { font-size: 12px; font-weight: 700; fill: #FFFFFF; }
  .b { font-size: 11px; fill: #334155; }
  .b-sm { font-size: 10px; fill: #475569; }
  .mono { font-family: 'JetBrains Mono', 'Liberation Mono', 'DejaVu Sans Mono', monospace; font-size: 10.5px; fill: #0F172A; }
  .mono-sm { font-family: 'JetBrains Mono', 'Liberation Mono', 'DejaVu Sans Mono', monospace; font-size: 9.5px; fill: #1E293B; }
  .badge { font-size: 9.5px; font-weight: 700; letter-spacing: 0.4px; }
"""

DEFS = """
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M0,1 L9,5 L0,9 z" fill="#334155"/>
    </marker>
    <marker id="arr-indigo" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M0,1 L9,5 L0,9 z" fill="#4338CA"/>
    </marker>
    <marker id="arr-teal" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M0,1 L9,5 L0,9 z" fill="#0F766E"/>
    </marker>
    <marker id="arr-amber" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M0,1 L9,5 L0,9 z" fill="#B45309"/>
    </marker>
    <marker id="arr-rose" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M0,1 L9,5 L0,9 z" fill="#BE123C"/>
    </marker>
  </defs>
"""

def wrap(name, w, h, body):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" style="max-width:100%;height:auto;background:#FFFFFF;border:1px solid #E2E8F0;border-radius:8px;">\n<style>{STYLE}</style>\n{DEFS}\n{body}\n</svg>\n'
    (OUT / name).write_text(svg, encoding="utf-8")

# 01 Semantic Layer Landscape
wrap("01-semantic-layer-landscape.svg", 760, 320, """
  <text x="24" y="28" class="title">The Shared Semantic Layer Architecture</text>
  <text x="24" y="45" class="subtitle">Adapted from Skill shot441.jpg &amp; SKILL.md — "thin agents on a smarter, shared substrate"</text>

  <!-- Consumers Row -->
  <rect x="24" y="64" width="150" height="44" rx="8" fill="#F1F5F9" stroke="#64748B" stroke-width="1.5"/>
  <text x="99" y="83" text-anchor="middle" class="h">Dashboards</text>
  <text x="99" y="99" text-anchor="middle" class="b-sm">BI &amp; Reporting</text>

  <rect x="192" y="64" width="150" height="44" rx="8" fill="#F1F5F9" stroke="#64748B" stroke-width="1.5"/>
  <text x="267" y="83" text-anchor="middle" class="h">Apps &amp; APIs</text>
  <text x="267" y="99" text-anchor="middle" class="b-sm">Storefront / Support</text>

  <rect x="360" y="64" width="150" height="44" rx="8" fill="#EEF2FF" stroke="#4338CA" stroke-width="1.8"/>
  <text x="435" y="83" text-anchor="middle" class="h" fill="#312E81">AI Agents</text>
  <text x="435" y="99" text-anchor="middle" class="b-sm">LLM + Tool Calls</text>

  <!-- Arrows down to Semantic Layer -->
  <line x1="99" y1="108" x2="99" y2="132" stroke="#334155" stroke-width="1.5" marker-end="url(#arr)"/>
  <line x1="267" y1="108" x2="267" y2="132" stroke="#334155" stroke-width="1.5" marker-end="url(#arr)"/>
  <line x1="435" y1="108" x2="435" y2="132" stroke="#4338CA" stroke-width="1.7" marker-end="url(#arr-indigo)"/>

  <!-- Semantic Layer Box -->
  <rect x="24" y="135" width="486" height="96" rx="10" fill="#EEF2FF" stroke="#4338CA" stroke-width="2"/>
  <text x="40" y="155" class="badge" fill="#4338CA">SHARED SEMANTIC LAYER (PUBLISHED ONCE)</text>

  <rect x="40" y="165" width="235" height="54" rx="6" fill="#FFFFFF" stroke="#6366F1" stroke-width="1.3"/>
  <text x="52" y="184" class="h" fill="#312E81">THE ONTOLOGY</text>
  <text x="52" y="200" class="b-sm">Customer · Order · Product · Clothing</text>
  <text x="52" y="213" class="mono-sm">returns: 30 days (from delivery)</text>

  <rect x="290" y="165" width="204" height="54" rx="6" fill="#FFFFFF" stroke="#0F766E" stroke-width="1.3"/>
  <text x="302" y="184" class="h" fill="#115E59">MAPPINGS</text>
  <text x="302" y="200" class="mono-sm">delivered →</text>
  <text x="302" y="213" class="mono-sm">shipping.delivered_at</text>

  <!-- Arrows down to Source Systems -->
  <line x1="145" y1="231" x2="145" y2="255" stroke="#334155" stroke-width="1.5" marker-end="url(#arr)"/>
  <line x1="388" y1="231" x2="388" y2="255" stroke="#0F766E" stroke-width="1.6" marker-end="url(#arr-teal)"/>

  <rect x="24" y="258" width="232" height="44" rx="8" fill="#F8FAFC" stroke="#475569" stroke-width="1.4"/>
  <text x="140" y="277" text-anchor="middle" class="h">Orders System</text>
  <text x="140" y="292" text-anchor="middle" class="mono-sm">orders (order_id, customer)</text>

  <rect x="278" y="258" width="232" height="44" rx="8" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.4"/>
  <text x="394" y="277" text-anchor="middle" class="h" fill="#115E59">Shipping System</text>
  <text x="394" y="292" text-anchor="middle" class="mono-sm">shipping (order_id, delivered_at)</text>

  <!-- Right Decision Panel -->
  <rect x="534" y="64" width="202" height="238" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="550" y="86" class="badge" fill="#334155">WHEN DO YOU NEED THIS?</text>

  <rect x="548" y="98" width="174" height="84" rx="6" fill="#FFFFFF" stroke="#94A3B8" stroke-width="1.2"/>
  <text x="560" y="116" class="h" fill="#334155">Simpler Option Suffices</text>
  <text x="560" y="133" class="b-sm">• 1 agent, narrow questions</text>
  <text x="560" y="148" class="b-sm">• No conflicting definitions</text>
  <text x="560" y="166" class="mono-sm">View / tool / MD skill</text>

  <rect x="548" y="194" width="174" height="94" rx="6" fill="#EEF2FF" stroke="#4338CA" stroke-width="1.4"/>
  <text x="560" y="212" class="h" fill="#312E81">Full Semantic Layer</text>
  <text x="560" y="229" class="b-sm">• Multi-agent / multi-team</text>
  <text x="560" y="244" class="b-sm">• Shared, ambiguous terms</text>
  <text x="560" y="259" class="b-sm">• Policy updates apply once</text>
  <text x="560" y="275" class="mono-sm">Ontology + Mappings</text>
""")

# 02 Competency & Ambiguity
wrap("02-competency-ambiguity.svg", 760, 260, """
  <text x="24" y="28" class="title">Starting With Competency Questions &amp; Term Disambiguation</text>
  <text x="24" y="45" class="subtitle">Skill Step 01 — "If the ontology cannot answer real questions, it is just a drawing."</text>

  <!-- Question box -->
  <rect x="24" y="72" width="190" height="80" rx="10" fill="#EEF2FF" stroke="#4338CA" stroke-width="1.8"/>
  <text x="40" y="94" class="badge" fill="#4338CA">1. TARGET QUESTION</text>
  <text x="40" y="118" class="h" fill="#1E1B4B">"Can I still return this?"</text>
  <text x="40" y="138" class="b-sm">Defines scope &amp; testability</text>

  <line x1="214" y1="112" x2="254" y2="112" stroke="#4338CA" stroke-width="1.8" marker-end="url(#arr-indigo)"/>

  <!-- Ambiguous term box -->
  <rect x="258" y="64" width="234" height="176" rx="10" fill="#FFFBEB" stroke="#B45309" stroke-width="1.6"/>
  <text x="274" y="84" class="badge" fill="#B45309">2. AUDIT AMBIGUOUS TERMS</text>

  <rect x="272" y="96" width="206" height="62" rx="6" fill="#FFFFFF" stroke="#F59E0B" stroke-width="1.2"/>
  <text x="284" y="114" class="h" fill="#92400E">Term: "delivered"</text>
  <text x="284" y="131" class="b-sm">Warehouse: left the building</text>
  <text x="284" y="147" class="b-sm">Courier: arrived at doorstep</text>

  <rect x="272" y="168" width="206" height="60" rx="6" fill="#FFFFFF" stroke="#F59E0B" stroke-width="1.2"/>
  <text x="284" y="186" class="h" fill="#92400E">Term: "30 days"</text>
  <text x="284" y="203" class="b-sm">Counts from ordered, shipped,</text>
  <text x="284" y="218" class="b-sm">or delivered date?</text>

  <line x1="492" y1="150" x2="532" y2="150" stroke="#0F766E" stroke-width="1.8" marker-end="url(#arr-teal)"/>

  <!-- Authoritative Decision -->
  <rect x="536" y="72" width="200" height="160" rx="10" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.8"/>
  <text x="552" y="94" class="badge" fill="#0F766E">3. EXPLICIT AGREEMENT</text>
  <text x="552" y="118" class="h" fill="#134E4A">Authoritative Choice</text>
  <text x="552" y="138" class="b-sm">✓ delivered = doorstep arrival</text>
  <text x="552" y="155" class="mono-sm">  (Shipping system)</text>
  <text x="552" y="177" class="b-sm">✓ 30 days counts from</text>
  <text x="552" y="193" class="b-sm">  the delivery date</text>
  <text x="552" y="216" class="b-sm" fill="#BE123C">Never let an LLM guess!</text>

  <!-- Note bar -->
  <rect x="24" y="176" width="190" height="64" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.3"/>
  <text x="38" y="196" class="h">Other examples:</text>
  <text x="38" y="214" class="b-sm">• "revenue" differs by dept.</text>
  <text x="38" y="229" class="b-sm">• Out-of-scope stays excluded</text>
""")

# 03 Domain Graph Hybrid
wrap("03-domain-graph-hybrid.svg", 760, 355, """
  <text x="24" y="28" class="title">Hybrid Domain Graph: Top-Down Experts + Bottom-Up Data</text>
  <text x="24" y="45" class="subtitle">Skill Step 02 (shot178.jpg, shot197.jpg, shot205.jpg) — Dots + lines = a graph</text>

  <!-- Top-Down Banner -->
  <rect x="24" y="60" width="348" height="46" rx="8" fill="#EEF2FF" stroke="#4338CA" stroke-width="1.5"/>
  <text x="38" y="79" class="badge" fill="#4338CA">TOP-DOWN PASS (DOMAIN EXPERTS)</text>
  <text x="38" y="96" class="b-sm">Orders, shipping &amp; returns teams define classes &amp; rules</text>

  <!-- Bottom-Up Banner -->
  <rect x="388" y="60" width="348" height="46" rx="8" fill="#FFFBEB" stroke="#B45309" stroke-width="1.5"/>
  <text x="402" y="79" class="badge" fill="#B45309">BOTTOM-UP PASS (EXISTING SOURCES)</text>
  <text x="402" y="96" class="b-sm">Chats, docs &amp; tables · LLM first pass → human verifies</text>

  <line x1="198" y1="106" x2="198" y2="124" stroke="#4338CA" stroke-width="1.5" marker-end="url(#arr-indigo)"/>
  <line x1="562" y1="106" x2="562" y2="124" stroke="#B45309" stroke-width="1.5" marker-end="url(#arr-amber)"/>

  <!-- Graph Container -->
  <rect x="24" y="128" width="712" height="208" rx="10" fill="#F8FAFC" stroke="#94A3B8" stroke-dasharray="5,4" stroke-width="1.4"/>

  <!-- Nodes: Customer, Order, Product, Gift card -->
  <rect x="46" y="198" width="114" height="38" rx="8" fill="#FFFFFF" stroke="#1E293B" stroke-width="1.8"/>
  <text x="103" y="221" text-anchor="middle" class="h">Customer</text>

  <rect x="252" y="198" width="114" height="38" rx="8" fill="#FFFFFF" stroke="#1E293B" stroke-width="1.8"/>
  <text x="309" y="221" text-anchor="middle" class="h">Order</text>

  <rect x="478" y="198" width="114" height="38" rx="8" fill="#FFFFFF" stroke="#1E293B" stroke-width="1.8"/>
  <text x="535" y="221" text-anchor="middle" class="h">Product</text>
  <text x="535" y="250" text-anchor="middle" class="mono-sm">price · size</text>

  <rect x="148" y="268" width="110" height="34" rx="8" fill="#FEF3C7" stroke="#B45309" stroke-width="1.5"/>
  <text x="203" y="289" text-anchor="middle" class="h" fill="#92400E">Gift card</text>

  <!-- Taxonomy Chain above Product -->
  <rect x="614" y="138" width="102" height="28" rx="6" fill="#EEF2FF" stroke="#4338CA" stroke-width="1.4"/>
  <text x="665" y="156" text-anchor="middle" class="h" fill="#312E81">Jacket</text>
  <rect x="614" y="178" width="102" height="28" rx="6" fill="#EEF2FF" stroke="#4338CA" stroke-width="1.4"/>
  <text x="665" y="196" text-anchor="middle" class="h" fill="#312E81">Outerwear</text>
  <rect x="614" y="218" width="102" height="28" rx="6" fill="#EEF2FF" stroke="#4338CA" stroke-width="1.4"/>
  <text x="665" y="236" text-anchor="middle" class="h" fill="#312E81">Clothing</text>

  <line x1="665" y1="166" x2="665" y2="177" stroke="#4338CA" stroke-width="1.4" marker-end="url(#arr-indigo)"/>
  <line x1="665" y1="206" x2="665" y2="217" stroke="#4338CA" stroke-width="1.4" marker-end="url(#arr-indigo)"/>
  <line x1="614" y1="232" x2="594" y2="222" stroke="#4338CA" stroke-width="1.4" marker-end="url(#arr-indigo)"/>
  <text x="665" y="264" text-anchor="middle" class="b-sm" fill="#4338CA">subClassOf chain</text>

  <!-- Edges -->
  <line x1="160" y1="217" x2="250" y2="217" stroke="#334155" stroke-width="1.6" marker-end="url(#arr)"/>
  <text x="205" y="210" text-anchor="middle" class="b-sm">places</text>

  <line x1="366" y1="217" x2="476" y2="217" stroke="#334155" stroke-width="1.6" marker-end="url(#arr)"/>
  <text x="421" y="210" text-anchor="middle" class="b-sm">contains</text>

  <line x1="168" y1="268" x2="122" y2="238" stroke="#B45309" stroke-width="1.4" marker-end="url(#arr-amber)"/>
  <text x="115" y="262" text-anchor="middle" class="b-sm" fill="#92400E">bought by</text>

  <line x1="242" y1="268" x2="278" y2="238" stroke="#B45309" stroke-width="1.4" marker-end="url(#arr-amber)"/>
  <text x="280" y="260" text-anchor="middle" class="b-sm" fill="#92400E">used on</text>

  <!-- Policy callout -->
  <rect x="292" y="138" width="218" height="46" rx="6" fill="#FFFFFF" stroke="#0F766E" stroke-width="1.4"/>
  <text x="304" y="156" class="h" fill="#115E59">Return within 30 days</text>
  <text x="304" y="173" class="b-sm">counts from: delivery date</text>
  <line x1="340" y1="184" x2="322" y2="198" stroke="#0F766E" stroke-width="1.2" stroke-dasharray="3,2"/>

  <!-- Date pills & system mapping -->
  <rect x="282" y="266" width="68" height="22" rx="11" fill="#F1F5F9" stroke="#64748B" stroke-width="1.1"/>
  <text x="316" y="281" text-anchor="middle" class="mono-sm">ordered</text>
  <rect x="358" y="266" width="68" height="22" rx="11" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.1"/>
  <text x="392" y="281" text-anchor="middle" class="mono-sm">shipped</text>
  <rect x="434" y="266" width="76" height="22" rx="11" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.4"/>
  <text x="472" y="281" text-anchor="middle" class="mono-sm">delivered</text>

  <rect x="274" y="302" width="88" height="24" rx="5" fill="#E2E8F0" stroke="#475569" stroke-width="1.1"/>
  <text x="318" y="318" text-anchor="middle" class="b-sm">Orders system</text>
  <rect x="378" y="302" width="128" height="24" rx="5" fill="#CCFBF1" stroke="#0F766E" stroke-width="1.2"/>
  <text x="442" y="318" text-anchor="middle" class="b-sm" fill="#115E59">Shipping system</text>

  <line x1="316" y1="288" x2="316" y2="302" stroke="#475569" stroke-width="1.2" stroke-dasharray="3,2"/>
  <line x1="392" y1="288" x2="416" y2="302" stroke="#0F766E" stroke-width="1.2" stroke-dasharray="3,2"/>
  <line x1="472" y1="288" x2="458" y2="302" stroke="#0F766E" stroke-width="1.2" stroke-dasharray="3,2"/>
""")

# 04 Shared Vocab Layering
wrap("04-shared-vocab-layering.svg", 760, 250, """
  <text x="24" y="28" class="title">Reusing Shared Vocabularies + Adding Local Rules</text>
  <text x="24" y="45" class="subtitle">Skill Step 03 (shot236.jpg) — Shared vocabularies give agreed names, not complete local rule sets</text>

  <!-- 4 Vocab Cards -->
  <rect x="24" y="66" width="166" height="62" rx="8" fill="#EEF2FF" stroke="#4338CA" stroke-width="1.5"/>
  <text x="38" y="86" class="h" fill="#312E81">schema.org</text>
  <text x="38" y="102" class="b-sm">Web / E-Commerce</text>
  <text x="38" y="117" class="mono-sm">merchantReturnDays</text>

  <rect x="206" y="66" width="166" height="62" rx="8" fill="#F8FAFC" stroke="#64748B" stroke-width="1.3"/>
  <text x="220" y="86" class="h">FIBO</text>
  <text x="220" y="102" class="b-sm">Finance</text>
  <text x="220" y="117" class="b-sm">Loans, mortgages, claims</text>

  <rect x="388" y="66" width="166" height="62" rx="8" fill="#F8FAFC" stroke="#64748B" stroke-width="1.3"/>
  <text x="402" y="86" class="h">SNOMED</text>
  <text x="402" y="102" class="b-sm">Healthcare</text>
  <text x="402" y="117" class="b-sm">Clinical hierarchies</text>

  <rect x="570" y="66" width="166" height="62" rx="8" fill="#F8FAFC" stroke="#64748B" stroke-width="1.3"/>
  <text x="584" y="86" class="h">GS1</text>
  <text x="584" y="102" class="b-sm">Retail / Supply Chain</text>
  <text x="584" y="117" class="b-sm">Global barcode IDs</text>

  <!-- Gap Demonstration -->
  <rect x="24" y="148" width="340" height="82" rx="8" fill="#FFF1F2" stroke="#BE123C" stroke-width="1.5"/>
  <text x="40" y="168" class="badge" fill="#BE123C">SCHEMA.ORG ALONE (GAP)</text>
  <text x="40" y="188" class="mono-sm">Jacket ⊂ Clothing   → not stated</text>
  <text x="40" y="206" class="mono-sm">30-day policy applies → not derivable</text>
  <text x="40" y="222" class="b-sm" fill="#881337">Vocabularies alone are not rule sets.</text>

  <line x1="364" y1="189" x2="394" y2="189" stroke="#0F766E" stroke-width="1.8" marker-end="url(#arr-teal)"/>

  <rect x="398" y="148" width="338" height="82" rx="8" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.5"/>
  <text x="414" y="168" class="badge" fill="#0F766E">SHARED TERMS + YOUR LOCAL RULES</text>
  <text x="414" y="188" class="mono-sm">Reuse: schema:Product, schema:merchantReturnDays</text>
  <text x="414" y="206" class="mono-sm">Add RDFS/OWL: Jacket → Outerwear → Clothing</text>
  <text x="414" y="222" class="b-sm" fill="#115E59">Now the 30-day rule becomes derivable!</text>
""")

# 05 RDF Triple Graph
wrap("05-rdf-triple-graph.svg", 760, 270, """
  <text x="24" y="28" class="title">RDF Triples, Global IRIs &amp; Typed Literals</text>
  <text x="24" y="45" class="subtitle">Skill Step 04 (shot252.jpg, shot256.jpg) — Ovals = entities (IRIs); Rectangle = typed literal value</text>

  <!-- Central Node order:42 -->
  <ellipse cx="136" cy="144" rx="76" ry="30" fill="#EEF2FF" stroke="#4338CA" stroke-width="2"/>
  <text x="136" y="140" text-anchor="middle" class="mono" font-weight="700">order:42</text>
  <text x="136" y="156" text-anchor="middle" class="b-sm" fill="#4338CA">Subject (thing)</text>

  <!-- Edge 1: placedBy -->
  <line x1="205" y1="126" x2="364" y2="86" stroke="#334155" stroke-width="1.6" marker-end="url(#arr)"/>
  <rect x="234" y="88" width="106" height="20" rx="4" fill="#FFFFFF" stroke="#CBD5E1"/>
  <text x="287" y="102" text-anchor="middle" class="mono-sm">store:placedBy</text>
  <ellipse cx="458" cy="84" rx="88" ry="24" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.8"/>
  <text x="458" y="88" text-anchor="middle" class="mono" font-weight="700">customer:maria</text>

  <!-- Edge 2: contains -->
  <line x1="212" y1="144" x2="364" y2="144" stroke="#334155" stroke-width="1.6" marker-end="url(#arr)"/>
  <rect x="236" y="128" width="102" height="20" rx="4" fill="#FFFFFF" stroke="#CBD5E1"/>
  <text x="287" y="142" text-anchor="middle" class="mono-sm">store:contains</text>
  <ellipse cx="458" cy="144" rx="88" ry="24" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.8"/>
  <text x="458" y="148" text-anchor="middle" class="mono" font-weight="700">bundle:winter-1</text>

  <!-- Edge 3: deliveredOn (literal) -->
  <line x1="205" y1="162" x2="352" y2="206" stroke="#B45309" stroke-width="1.6" marker-end="url(#arr-amber)"/>
  <rect x="224" y="176" width="118" height="20" rx="4" fill="#FFFFFF" stroke="#FCD34D"/>
  <text x="283" y="190" text-anchor="middle" class="mono-sm">store:deliveredOn</text>
  <rect x="356" y="186" width="204" height="36" rx="4" fill="#FFFBEB" stroke="#B45309" stroke-width="1.8"/>
  <text x="458" y="203" text-anchor="middle" class="mono" font-weight="700">"2026-10-23"^^xsd:date</text>
  <text x="458" y="216" text-anchor="middle" class="b-sm" fill="#92400E">Typed literal (a value, not a thing)</text>

  <!-- Prefix Expansion Box -->
  <rect x="576" y="64" width="164" height="158" rx="8" fill="#F8FAFC" stroke="#94A3B8" stroke-width="1.3"/>
  <text x="588" y="84" class="badge" fill="#334155">PREFIX EXPANSION</text>
  <text x="588" y="103" class="b-sm">Short name → Full IRI</text>
  <text x="588" y="124" class="mono-sm" font-weight="700">customer:maria</text>
  <text x="588" y="137" class="b-sm">store.example/customer/maria</text>
  <text x="588" y="158" class="mono-sm" font-weight="700">store:deliveredOn</text>
  <text x="588" y="171" class="b-sm">store.example/ns#deliveredOn</text>
  <text x="588" y="192" class="mono-sm" font-weight="700">schema:Product</text>
  <text x="588" y="205" class="b-sm">schema.org/Product</text>

  <!-- Linnaeus bar -->
  <rect x="24" y="232" width="716" height="26" rx="6" fill="#F1F5F9" stroke="#CBD5E1"/>
  <text x="382" y="249" text-anchor="middle" class="b-sm">Analogy (shot256.jpg): Linnaeus (1758) gave each species one shared name (Homo sapiens) — IRIs do the same for data.</text>
""")

# 06 RDFS Inference Flow
wrap("06-rdfs-inference-flow.svg", 760, 290, """
  <text x="24" y="28" class="title">How RDFS Inference Works — And Why It Is NOT Validation</text>
  <text x="24" y="45" class="subtitle">Skill Step 05 (shot283.jpg, shot286.jpg, shot293.jpg) — "CONCLUDES · DOESN'T CHECK"</text>

  <!-- Example 1: subClassOf -->
  <rect x="24" y="62" width="232" height="58" rx="8" fill="#F8FAFC" stroke="#64748B" stroke-width="1.3"/>
  <text x="36" y="80" class="badge" fill="#334155">FACT + SUBCLASS RULES</text>
  <text x="36" y="96" class="mono-sm">item:42-1 a store:Jacket .</text>
  <text x="36" y="110" class="mono-sm">Jacket ⊂ Outerwear ⊂ Clothing</text>

  <line x1="256" y1="91" x2="294" y2="91" stroke="#4338CA" stroke-width="1.7" marker-end="url(#arr-indigo)"/>
  <rect x="298" y="68" width="130" height="46" rx="8" fill="#EEF2FF" stroke="#4338CA" stroke-width="1.8"/>
  <text x="363" y="88" text-anchor="middle" class="h" fill="#312E81">RDFS</text>
  <text x="363" y="103" text-anchor="middle" class="h" fill="#312E81">Reasoner</text>
  <line x1="428" y1="91" x2="466" y2="91" stroke="#0F766E" stroke-width="1.7" marker-end="url(#arr-teal)"/>

  <rect x="470" y="62" width="266" height="58" rx="8" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.5"/>
  <text x="484" y="80" class="badge" fill="#0F766E">INFERRED (VALID)</text>
  <text x="484" y="97" class="mono-sm" font-weight="700">⇒ item:42-1 a store:Outerwear .</text>
  <text x="484" y="111" class="mono-sm" font-weight="700">⇒ item:42-1 a store:Clothing .</text>

  <!-- Example 2: domain/range -->
  <rect x="24" y="136" width="232" height="60" rx="8" fill="#F8FAFC" stroke="#64748B" stroke-width="1.3"/>
  <text x="36" y="154" class="badge" fill="#334155">FACT + DOMAIN / RANGE</text>
  <text x="36" y="170" class="mono-sm">order:42 store:placedBy maria .</text>
  <text x="36" y="185" class="mono-sm">domain: Order · range: Customer</text>

  <line x1="256" y1="166" x2="294" y2="166" stroke="#4338CA" stroke-width="1.7" marker-end="url(#arr-indigo)"/>
  <rect x="298" y="143" width="130" height="46" rx="8" fill="#EEF2FF" stroke="#4338CA" stroke-width="1.8"/>
  <text x="363" y="163" text-anchor="middle" class="h" fill="#312E81">RDFS</text>
  <text x="363" y="178" text-anchor="middle" class="h" fill="#312E81">Reasoner</text>
  <line x1="428" y1="166" x2="466" y2="166" stroke="#0F766E" stroke-width="1.7" marker-end="url(#arr-teal)"/>

  <rect x="470" y="136" width="266" height="60" rx="8" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.5"/>
  <text x="484" y="154" class="badge" fill="#0F766E">INFERRED (VALID)</text>
  <text x="484" y="171" class="mono-sm" font-weight="700">⇒ order:42 a store:Order .</text>
  <text x="484" y="186" class="mono-sm" font-weight="700">⇒ customer:maria a store:Customer .</text>

  <!-- Example 3: Gift card trap -->
  <rect x="24" y="212" width="232" height="60" rx="8" fill="#FFF1F2" stroke="#BE123C" stroke-width="1.4"/>
  <text x="36" y="230" class="badge" fill="#BE123C">DIRTY DATA INPUT</text>
  <text x="36" y="246" class="mono-sm">order:45 store:placedBy</text>
  <text x="36" y="261" class="mono-sm">         giftcard:GC-7781 .</text>

  <line x1="256" y1="242" x2="294" y2="242" stroke="#BE123C" stroke-width="1.7" marker-end="url(#arr-rose)"/>
  <rect x="298" y="219" width="130" height="46" rx="8" fill="#FFFBEB" stroke="#B45309" stroke-width="1.8"/>
  <text x="363" y="239" text-anchor="middle" class="h" fill="#92400E">RDFS</text>
  <text x="363" y="254" text-anchor="middle" class="b-sm" fill="#92400E">No Error!</text>
  <line x1="428" y1="242" x2="466" y2="242" stroke="#BE123C" stroke-width="1.7" marker-end="url(#arr-rose)"/>

  <rect x="470" y="212" width="266" height="60" rx="8" fill="#FFF1F2" stroke="#BE123C" stroke-width="1.8"/>
  <text x="484" y="230" class="badge" fill="#BE123C">NONSENSE CONCLUSION</text>
  <text x="484" y="247" class="mono-sm" font-weight="700">⇒ giftcard:GC-7781 a store:Customer .</text>
  <text x="484" y="262" class="b-sm" fill="#881337">Use SHACL (Ch. 8) to catch bad data!</text>
""")

# 07 OWL Four Axioms
wrap("07-owl-four-axioms.svg", 760, 315, """
  <text x="24" y="28" class="title">The Four OWL Axioms Filling RDFS's Expressiveness Gaps</text>
  <text x="24" y="45" class="subtitle">Skill Step 06 (shot316.jpg, shot321.jpg, shot326.jpg, shot329.jpg, shot340.jpg)</text>

  <!-- Card 1: Disjoint -->
  <rect x="24" y="62" width="348" height="110" rx="8" fill="#F8FAFC" stroke="#4338CA" stroke-width="1.5"/>
  <text x="38" y="82" class="badge" fill="#4338CA">1. DISJOINT CLASSES (NO OVERLAP)</text>
  <circle cx="112" cy="116" r="24" fill="#EEF2FF" stroke="#4338CA" stroke-width="1.5"/>
  <text x="112" y="120" text-anchor="middle" class="b-sm" font-weight="700">Jacket</text>
  <line x1="150" y1="90" x2="150" y2="142" stroke="#BE123C" stroke-width="2.5"/>
  <circle cx="188" cy="116" r="24" fill="#FFF1F2" stroke="#BE123C" stroke-width="1.5"/>
  <text x="188" y="120" text-anchor="middle" class="b-sm" font-weight="700">Shoes</text>
  <text x="232" y="114" class="b-sm">Contradiction if</text>
  <text x="232" y="128" class="b-sm">typed as both!</text>
  <text x="38" y="160" class="mono-sm">store:Jacket owl:disjointWith store:Shoes .</text>

  <!-- Card 2: Inverse -->
  <rect x="388" y="62" width="348" height="110" rx="8" fill="#F8FAFC" stroke="#0F766E" stroke-width="1.5"/>
  <text x="402" y="82" class="badge" fill="#0F766E">2. INVERSE PROPERTIES (OPPOSITES)</text>
  <rect x="412" y="102" width="84" height="28" rx="14" fill="#FFFFFF" stroke="#1E293B" stroke-width="1.4"/>
  <text x="454" y="120" text-anchor="middle" class="b-sm" font-weight="700">Maria</text>
  <rect x="614" y="102" width="84" height="28" rx="14" fill="#FFFFFF" stroke="#1E293B" stroke-width="1.4"/>
  <text x="656" y="120" text-anchor="middle" class="b-sm" font-weight="700">order:42</text>
  <line x1="496" y1="110" x2="612" y2="110" stroke="#334155" stroke-width="1.5" marker-end="url(#arr)"/>
  <text x="554" y="104" text-anchor="middle" class="mono-sm">places</text>
  <line x1="614" y1="124" x2="498" y2="124" stroke="#0F766E" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#arr-teal)"/>
  <text x="554" y="139" text-anchor="middle" class="mono-sm" fill="#0F766E">⇒ placedBy</text>
  <text x="402" y="160" class="mono-sm">store:places owl:inverseOf store:placedBy .</text>

  <!-- Card 3: Transitive -->
  <rect x="24" y="186" width="348" height="114" rx="8" fill="#F8FAFC" stroke="#4338CA" stroke-width="1.5"/>
  <text x="38" y="206" class="badge" fill="#4338CA">3. TRANSITIVE PROPERTIES (CHAINS)</text>
  <rect x="38" y="220" width="76" height="26" rx="13" fill="#FFFFFF" stroke="#1E293B" stroke-width="1.3"/>
  <text x="76" y="237" text-anchor="middle" class="b-sm">order:42</text>
  <rect x="152" y="220" width="84" height="26" rx="13" fill="#FFFFFF" stroke="#1E293B" stroke-width="1.3"/>
  <text x="194" y="237" text-anchor="middle" class="b-sm">winter-1</text>
  <rect x="274" y="220" width="84" height="26" rx="13" fill="#FFFFFF" stroke="#1E293B" stroke-width="1.3"/>
  <text x="316" y="237" text-anchor="middle" class="b-sm">item:42-1</text>
  <line x1="114" y1="233" x2="150" y2="233" stroke="#334155" stroke-width="1.4" marker-end="url(#arr)"/>
  <line x1="236" y1="233" x2="272" y2="233" stroke="#334155" stroke-width="1.4" marker-end="url(#arr)"/>
  <path d="M 76 246 Q 196 276 314 248" fill="none" stroke="#4338CA" stroke-width="1.6" stroke-dasharray="4,2" marker-end="url(#arr-indigo)"/>
  <text x="196" y="272" text-anchor="middle" class="mono-sm" fill="#4338CA">⇒ contains</text>
  <text x="38" y="290" class="mono-sm">store:contains a owl:TransitiveProperty .</text>

  <!-- Card 4: Functional + sameAs warning -->
  <rect x="388" y="186" width="348" height="114" rx="8" fill="#FFFBEB" stroke="#B45309" stroke-width="1.6"/>
  <text x="402" y="206" class="badge" fill="#B45309">4. FUNCTIONAL (AT MOST 1) — MERGE RISK!</text>
  <text x="402" y="224" class="mono-sm">store:placedBy a owl:FunctionalProperty .</text>
  <text x="402" y="242" class="mono-sm">order:42 → customer:maria  AND  import:sam</text>
  <text x="402" y="261" class="mono-sm" fill="#BE123C" font-weight="700">⇒ customer:maria owl:sameAs import:sam</text>
  <text x="402" y="278" class="b-sm" fill="#92400E">No Unique Name Assumption! Guard with:</text>
  <text x="402" y="292" class="mono-sm" fill="#0F766E">customer:maria owl:differentFrom import:sam</text>
""")

# 08 SHACL Validation Flow
wrap("08-shacl-validation-flow.svg", 760, 315, """
  <text x="24" y="28" class="title">SHACL Closed-World Validation Flow &amp; Comparison to OWL</text>
  <text x="24" y="45" class="subtitle">Skill Step 07 (shot355.jpg, shot367.jpg, shot371.jpg)</text>

  <!-- Inputs -->
  <rect x="24" y="64" width="182" height="62" rx="8" fill="#F8FAFC" stroke="#64748B" stroke-width="1.4"/>
  <text x="36" y="83" class="badge" fill="#334155">STORED DATA GRAPH</text>
  <text x="36" y="100" class="mono-sm">order:42, 43, 44, 45</text>
  <text x="36" y="114" class="b-sm">(Checked as-is, raw)</text>

  <rect x="24" y="138" width="182" height="62" rx="8" fill="#EEF2FF" stroke="#4338CA" stroke-width="1.4"/>
  <text x="36" y="157" class="badge" fill="#4338CA">SHACL SHAPES GRAPH</text>
  <text x="36" y="174" class="mono-sm">store:OrderShape</text>
  <text x="36" y="188" class="mono-sm">store:OrderCustomerShape</text>

  <line x1="206" y1="95" x2="246" y2="122" stroke="#334155" stroke-width="1.5" marker-end="url(#arr)"/>
  <line x1="206" y1="169" x2="246" y2="142" stroke="#4338CA" stroke-width="1.5" marker-end="url(#arr-indigo)"/>

  <!-- Validator -->
  <rect x="250" y="98" width="132" height="68" rx="10" fill="#0F766E" stroke="#115E59" stroke-width="1.8"/>
  <text x="316" y="124" text-anchor="middle" class="h-white">SHACL</text>
  <text x="316" y="140" text-anchor="middle" class="h-white">Validator</text>
  <text x="316" y="155" text-anchor="middle" font-size="9.5" fill="#CCFBF1">Closed World</text>

  <line x1="382" y1="132" x2="418" y2="132" stroke="#BE123C" stroke-width="1.7" marker-end="url(#arr-rose)"/>

  <!-- Report -->
  <rect x="422" y="64" width="314" height="136" rx="8" fill="#FFF1F2" stroke="#BE123C" stroke-width="1.6"/>
  <text x="436" y="83" class="badge" fill="#BE123C">VALIDATION REPORT (4 VIOLATIONS)</text>
  <text x="436" y="102" class="mono-sm">order:42 · placedBy    · sh:maxCount 1</text>
  <text x="436" y="118" class="mono-sm">order:43 · placedBy    · sh:minCount 1</text>
  <text x="436" y="134" class="mono-sm">order:44 · deliveredOn · sh:datatype</text>
  <text x="436" y="150" class="mono-sm">order:45 · placedBy    · sh:class</text>
  <line x1="436" y1="160" x2="720" y2="160" stroke="#FDA4AF" stroke-width="1"/>
  <text x="436" y="176" class="b-sm" fill="#881337">Structured fields for humans or agents:</text>
  <text x="436" y="191" class="mono-sm" fill="#881337">focusNode · resultPath · value · sourceShape</text>

  <!-- Open vs Closed comparison bar -->
  <rect x="24" y="218" width="348" height="82" rx="8" fill="#EEF2FF" stroke="#4338CA" stroke-dasharray="5,3" stroke-width="1.5"/>
  <text x="40" y="238" class="badge" fill="#4338CA">OWL · OPEN WORLD (INFERENCE)</text>
  <text x="40" y="256" class="h" fill="#1E1B4B">Works out new facts</text>
  <text x="40" y="274" class="b-sm">Missing isn't false — might just be unknown.</text>
  <text x="40" y="290" class="mono-sm">order:43 (no customer) → no error</text>

  <rect x="388" y="218" width="348" height="82" rx="8" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.8"/>
  <text x="404" y="238" class="badge" fill="#0F766E">SHACL · CLOSED WORLD (VALIDATION)</text>
  <text x="404" y="256" class="h" fill="#134E4A">Checks the data you have</text>
  <text x="404" y="274" class="b-sm">If it is not stored, it is a violation.</text>
  <text x="404" y="290" class="mono-sm">order:43 (no customer) → violation!</text>
""")

# 09 Agent Grounding Loop
wrap("09-agent-grounding-loop.svg", 760, 360, """
  <text x="24" y="28" class="title">The 5-Step Neurosymbolic AI Agent Grounding Loop</text>
  <text x="24" y="45" class="subtitle">Skill Step 08 (shot420.jpg) — Probabilistic on the inside, logical guardrails on the outside</text>

  <!-- Step 1 -->
  <rect x="24" y="66" width="430" height="44" rx="8" fill="#EEF2FF" stroke="#4338CA" stroke-width="1.6"/>
  <text x="40" y="84" class="badge" fill="#4338CA">STEP 1 · QUESTION (LLM — THE GUESSING PART)</text>
  <text x="40" y="101" class="b">"Can I just return the jacket?" ("fits like a sleeping bag")</text>

  <line x1="239" y1="110" x2="239" y2="124" stroke="#4338CA" stroke-width="1.6" marker-end="url(#arr-indigo)"/>

  <!-- Step 2 -->
  <rect x="24" y="126" width="430" height="44" rx="8" fill="#F8FAFC" stroke="#334155" stroke-width="1.6"/>
  <text x="40" y="144" class="badge" fill="#334155">STEP 2 · TOOL CALL (SPEAKS ONTOLOGY LANGUAGE)</text>
  <text x="40" y="161" class="mono-sm">returnWindow(item: item:42-1, order: order:42)  # typed: Jacket</text>

  <line x1="239" y1="170" x2="239" y2="184" stroke="#334155" stroke-width="1.6" marker-end="url(#arr)"/>

  <!-- Step 3 -->
  <rect x="24" y="186" width="430" height="54" rx="8" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.6"/>
  <text x="40" y="204" class="badge" fill="#0F766E">STEP 3 · ONTOLOGY (RDFS / OWL REASONER)</text>
  <text x="40" y="220" class="mono-sm">order:42 → winter-1 → item:42-1 (transitive contains)</text>
  <text x="40" y="233" class="mono-sm">Jacket ⊂ Clothing ⇒ Return within 30 days from delivery</text>

  <line x1="239" y1="240" x2="239" y2="254" stroke="#0F766E" stroke-width="1.6" marker-end="url(#arr-teal)"/>

  <!-- Step 4 -->
  <rect x="24" y="256" width="430" height="62" rx="8" fill="#FFFBEB" stroke="#B45309" stroke-width="1.6"/>
  <text x="40" y="274" class="badge" fill="#B45309">STEP 4 · MAPPINGS → DETERMINISTIC SQL</text>
  <text x="40" y="290" class="b-sm">"delivered" → courier system (shipping.delivered_at), NOT warehouse</text>
  <text x="40" y="306" class="mono-sm">SELECT s.delivered_at FROM orders o JOIN shipping s ... → 2026-10-23</text>

  <!-- Arrow from Step 4 to Step 5 -->
  <path d="M 454 286 L 494 286 L 494 185 L 516 185" fill="none" stroke="#0F766E" stroke-width="1.8" marker-end="url(#arr-teal)"/>

  <!-- Step 5 Receipt Card -->
  <rect x="520" y="96" width="216" height="190" rx="10" fill="#FFFFFF" stroke="#0F172A" stroke-width="2"/>
  <rect x="520" y="96" width="216" height="32" rx="9" fill="#0F172A"/>
  <text x="628" y="117" text-anchor="middle" class="h-white">STEP 5 · ANSWER + RECEIPT</text>

  <text x="536" y="148" class="h" fill="#0F766E">"Yes · 5 days left to return it"</text>
  <line x1="536" y1="158" x2="720" y2="158" stroke="#CBD5E1" stroke-dasharray="4,2"/>

  <text x="536" y="176" class="badge" fill="#64748B">AUDITABLE PROVENANCE</text>
  <text x="536" y="198" class="mono-sm" font-weight="700">rule   </text><text x="594" y="198" class="mono-sm">Clothing · 30 days</text>
  <text x="536" y="218" class="mono-sm" font-weight="700">dates  </text><text x="594" y="218" class="mono-sm">delivered 25 days ago</text>
  <text x="536" y="238" class="mono-sm" font-weight="700">tables </text><text x="594" y="238" class="mono-sm">orders, shipping</text>
  <rect x="534" y="250" width="188" height="24" rx="4" fill="#FEF3C7" stroke="#F59E0B"/>
  <text x="542" y="266" class="mono-sm" font-weight="700">answer  5 days left</text>

  <!-- Caveat footer -->
  <rect x="24" y="328" width="712" height="24" rx="5" fill="#F1F5F9" stroke="#CBD5E1"/>
  <text x="380" y="344" text-anchor="middle" class="b-sm">Guardrail reminder (t=34:27): LLMs can still pass a wrong order ID in Step 2 — always validate tool arguments!</text>
""")

# 10 Prerequisite Map
wrap("10-prerequisite-map.svg", 760, 210, """
  <text x="24" y="28" class="title">Prerequisite &amp; 8-Step Learning Map</text>
  <text x="24" y="45" class="subtitle">Read left to right — each layer builds directly on the concepts and artifacts before it</text>

  <!-- Phase 1 -->
  <rect x="24" y="68" width="128" height="114" rx="8" fill="#F1F5F9" stroke="#64748B" stroke-width="1.5"/>
  <text x="88" y="88" text-anchor="middle" class="badge" fill="#334155">ORIENTATION</text>
  <rect x="34" y="98" width="108" height="32" rx="5" fill="#FFFFFF" stroke="#94A3B8"/>
  <text x="88" y="118" text-anchor="middle" class="b-sm" font-weight="700">Ch. 1 · Intro</text>
  <text x="88" y="150" text-anchor="middle" class="b-sm">Gruber formula</text>
  <text x="88" y="165" text-anchor="middle" class="b-sm">&amp; scope gate</text>

  <line x1="152" y1="125" x2="168" y2="125" stroke="#334155" stroke-width="1.6" marker-end="url(#arr)"/>

  <!-- Phase 2: Design -->
  <rect x="172" y="68" width="160" height="114" rx="8" fill="#FFFBEB" stroke="#B45309" stroke-width="1.5"/>
  <text x="252" y="88" text-anchor="middle" class="badge" fill="#B45309">DESIGN (STEPS 01–03)</text>
  <rect x="182" y="98" width="140" height="22" rx="4" fill="#FFFFFF" stroke="#F59E0B"/>
  <text x="252" y="113" text-anchor="middle" class="b-sm">Ch. 2 · Questions (01)</text>
  <rect x="182" y="124" width="140" height="22" rx="4" fill="#FFFFFF" stroke="#F59E0B"/>
  <text x="252" y="139" text-anchor="middle" class="b-sm">Ch. 3 · Graph Model (02)</text>
  <rect x="182" y="150" width="140" height="22" rx="4" fill="#FFFFFF" stroke="#F59E0B"/>
  <text x="252" y="165" text-anchor="middle" class="b-sm">Ch. 4 · Vocab Reuse (03)</text>

  <line x1="332" y1="125" x2="348" y2="125" stroke="#334155" stroke-width="1.6" marker-end="url(#arr)"/>

  <!-- Phase 3: W3C Stack -->
  <rect x="352" y="68" width="212" height="114" rx="8" fill="#EEF2FF" stroke="#4338CA" stroke-width="1.5"/>
  <text x="458" y="88" text-anchor="middle" class="badge" fill="#4338CA">W3C STACK (STEPS 04–07)</text>
  <rect x="362" y="98" width="92" height="32" rx="4" fill="#FFFFFF" stroke="#6366F1"/>
  <text x="408" y="112" text-anchor="middle" class="b-sm" font-weight="700">Ch. 5 · RDF</text>
  <text x="408" y="124" text-anchor="middle" font-size="9" fill="#475569">SPARQL (04)</text>
  <rect x="462" y="98" width="92" height="32" rx="4" fill="#FFFFFF" stroke="#6366F1"/>
  <text x="508" y="112" text-anchor="middle" class="b-sm" font-weight="700">Ch. 6 · RDFS</text>
  <text x="508" y="124" text-anchor="middle" font-size="9" fill="#475569">Inference (05)</text>
  <rect x="362" y="138" width="92" height="32" rx="4" fill="#FFFFFF" stroke="#6366F1"/>
  <text x="408" y="152" text-anchor="middle" class="b-sm" font-weight="700">Ch. 7 · OWL</text>
  <text x="408" y="164" text-anchor="middle" font-size="9" fill="#475569">Axioms (06)</text>
  <rect x="462" y="138" width="92" height="32" rx="4" fill="#FFFFFF" stroke="#0F766E"/>
  <text x="508" y="152" text-anchor="middle" class="b-sm" font-weight="700">Ch. 8 · SHACL</text>
  <text x="508" y="164" text-anchor="middle" font-size="9" fill="#0F766E">Validation (07)</text>

  <line x1="564" y1="125" x2="580" y2="125" stroke="#0F766E" stroke-width="1.6" marker-end="url(#arr-teal)"/>

  <!-- Phase 4: Runtime & Capstone -->
  <rect x="584" y="68" width="152" height="114" rx="8" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.5"/>
  <text x="660" y="88" text-anchor="middle" class="badge" fill="#0F766E">RUNTIME &amp; PRACTICE</text>
  <rect x="594" y="98" width="132" height="34" rx="4" fill="#FFFFFF" stroke="#0F766E"/>
  <text x="660" y="113" text-anchor="middle" class="b-sm" font-weight="700">Ch. 9 · AI Agent</text>
  <text x="660" y="125" text-anchor="middle" font-size="9" fill="#0F766E">5-step loop (08)</text>
  <rect x="594" y="138" width="132" height="32" rx="4" fill="#CCFBF1" stroke="#0F766E"/>
  <text x="660" y="158" text-anchor="middle" class="b-sm" font-weight="700">Capstone Project</text>

  <text x="380" y="198" text-anchor="middle" class="b-sm">Note: provenance.json models Steps 01→08 linearly; real teams iterate back as requirements &amp; data evolve.</text>
""")

print(f"Generated {len(list(OUT.glob('*.svg')))} SVG diagrams in {OUT}")
