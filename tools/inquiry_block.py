# ---------------- buyer inquiry (same Formspree form as the old site) ----------------
inq_style = '''
.inq{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:48px;align-items:start}
.form{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:18px 16px;background:var(--card);border:1px solid var(--line);border-radius:22px;padding:clamp(20px,3vw,36px)}
.form .full{grid-column:1/-1}
.form label,.form legend{display:flex;flex-direction:column;gap:6px;font-size:14px;font-weight:600}
.form input[type=text],.form input[type=email],.form input[type=tel],.form select,.form textarea{font:inherit;font-weight:400;font-size:16px;color:var(--ink);background:var(--bg);border:1px solid var(--line);border-radius:12px;padding:12px 14px;min-height:48px;width:100%}
.form textarea{min-height:140px;resize:vertical}
.form input:focus-visible,.form select:focus-visible,.form textarea:focus-visible{outline:2px solid var(--green);outline-offset:1px;border-color:var(--green)}
.form fieldset{border:0;padding:0;margin:0}
.form .checks{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.form .checks label,.form .consent{flex-direction:row;align-items:center;gap:8px;font-weight:400}
.form .checks label{border:1px solid var(--line);border-radius:999px;padding:8px 14px;min-height:44px;cursor:pointer}
.form .checks label:has(input:checked){border-color:var(--green);color:var(--green)}
.form input[type=checkbox]{width:18px;height:18px;accent-color:var(--green);flex:none}
.form .req{color:var(--green)}
.form .hp{position:absolute;left:-9999px}
.form button{justify-self:start;border:0;cursor:pointer;font:inherit}
.form .status{font-size:15px;margin:0}
.form .status.ok{color:var(--green);font-weight:600}
.form .status.err{color:#b3261e}
.side{display:grid;gap:14px}
.side .box{border:1px solid var(--line);border-radius:18px;padding:22px;font-size:15px}
.side .box b{display:block;font-size:12px;color:var(--mute);font-weight:400;margin-bottom:6px}
.side a{color:inherit}
@media(max-width:900px){.inq{grid-template-columns:minmax(0,1fr)}}
@media(max-width:600px){.form{grid-template-columns:minmax(0,1fr)}}
'''


def field(name, label, ph='', typ='text', req=True, full=False, auto=''):
    star = ' <span class="req" aria-hidden="true">*</span>' if req else ''
    return (f'<label{" class=\"full\"" if full else ""}><span>{label}{star}</span>'
            f'<input type="{typ}" name="{name}" placeholder="{e(ph)}"{" required" if req else ""}{f" autocomplete={chr(34)}{auto}{chr(34)}" if auto else ""}></label>')


checks = ''.join(f'<label><input type="checkbox" name="products" value="{e(n)}">{e(n)}</label>' for _, n, _ in LINES)
inq_body = f''' <section class="phead">
  <div class="wrap">
   <div class="lbl">Buyer inquiry</div>
   <h1>Become our partner.</h1>
   <p>Import, distribution and OEM/ODM partnership inquiries. Our team responds within 2 business days.</p>
  </div>
 </section>
 <section class="sec">
  <div class="wrap inq">
   <form class="form" id="inq" action="https://formspree.io/f/mjgnnodd" method="POST">
    <input type="text" name="_gotcha" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
    <input type="hidden" name="_subject" value="[LALUCELL] New Global Inquiry">
    <input type="hidden" name="language" id="inq-lang" value="en">
    {field('company', 'Company name', 'Company name', auto='organization')}
    {field('country', 'Country', 'Country', auto='country-name')}
    {field('contactName', 'Contact name', 'Full name', auto='name')}
    {field('jobTitle', 'Job title', 'Job title (optional)', req=False, auto='organization-title')}
    {field('email', 'Email', 'you@company.com', typ='email', auto='email')}
    {field('phone', 'Phone', '+00 00 0000 0000', typ='tel', req=False, auto='tel')}
    <fieldset class="full"><legend>Products of interest (select all that apply)</legend><div class="checks">{checks}</div></fieldset>
    <label><span>Inquiry type <span class="req" aria-hidden="true">*</span></span><select name="inquiryType" required><option value="Import/Distribution">Import / Distribution</option><option value="OEM/ODM">OEM / ODM partnership</option><option value="OTHER">Other</option></select></label>
    {field('moq', 'Estimated order volume (MOQ)', 'e.g. 5,000 units', req=False)}
    <label class="full"><span>Message <span class="req" aria-hidden="true">*</span></span><textarea name="message" placeholder="Tell us about your business and inquiry" required></textarea></label>
    <label class="consent full"><input type="checkbox" name="privacyConsent" value="agreed" required><span>I agree to the collection and use of my personal information. <span class="req" aria-hidden="true">*</span></span></label>
    <button class="btn" type="submit">Send inquiry</button>
    <p class="status full" id="inq-status" role="status" aria-live="polite"></p>
   </form>
   <aside class="side">
    <div class="box"><b>Direct contact</b><a href="mailto:lalucell@biocosinc.com">lalucell@biocosinc.com</a><br><a href="tel:+823180280480">+82-31-8028-0480</a></div>
    <div class="box"><b>Head office</b>C-756, 135, Misagangbyeonhangang-ro, Hanam-si, Gyeonggi-do, Republic of Korea</div>
    <div class="box"><b>What to include</b>Your target markets, sales channels and the lines you are interested in help us prepare pricing and MOQ for you.</div>
   </aside>
  </div>
 </section>
'''
inq_script = '''<script>
{
 const f=document.getElementById('inq'),st=document.getElementById('inq-status'),btn=f.querySelector('button');
 document.getElementById('inq-lang').value=document.documentElement.lang;
 const MSG={sending:'Sending…',ok:'Thank you. Your inquiry has been sent, and our team will reply within 2 business days.',err:'Sorry, your inquiry could not be sent. Please try again or email lalucell@biocosinc.com.'};
 f.addEventListener('submit',async ev=>{
  ev.preventDefault();
  btn.disabled=true;st.className='status full';st.textContent=MSG.sending;
  try{
   const r=await fetch(f.action,{method:'POST',body:new FormData(f),headers:{Accept:'application/json'}});
   if(!r.ok)throw new Error(r.status);
   f.reset();st.classList.add('ok');st.textContent=MSG.ok;
  }catch(_){st.classList.add('err');st.textContent=MSG.err}
  finally{btn.disabled=false}
 });
}
</script>'''
page('inquiry.html', 'Buyer inquiry · LALUCELL',
     'The buyer inquiry page of the LALUCELL English brand site. A partnership form for import, distribution and OEM/ODM inquiries asks for company, country, contact details, product lines of interest, inquiry type, estimated order volume and a message, beside direct contact details.',
     'inquiry.html', inq_style, inq_body, inq_script)
