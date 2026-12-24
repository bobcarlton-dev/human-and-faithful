EN_TABS = ('      <button type="button" role="tab" id="pt-4" aria-controls="pr-4" aria-selected="false">Teach us to number our days</button>\n'
 '      <button type="button" role="tab" id="pt-5" aria-controls="pr-5" aria-selected="false">Knowledge that benefits</button>\n'
 '      <button type="button" role="tab" id="pt-6" aria-controls="pr-6" aria-selected="false">From the unreal to the real</button>\n'
 '      <button type="button" role="tab" id="pt-7" aria-controls="pr-7" aria-selected="false">May all beings be happy</button>\n')
ES_TABS = ('      <button type="button" role="tab" id="pt-4" aria-controls="pr-4" aria-selected="false">Enséñanos a contar nuestros días</button>\n'
 '      <button type="button" role="tab" id="pt-5" aria-controls="pr-5" aria-selected="false">Un saber que haga bien</button>\n'
 '      <button type="button" role="tab" id="pt-6" aria-controls="pr-6" aria-selected="false">De lo irreal a lo real</button>\n'
 '      <button type="button" role="tab" id="pt-7" aria-controls="pr-7" aria-selected="false">Que todos los seres sean felices</button>\n')
def panel(n, body, src):
    return f'    <div class="prayer" id="pr-{n}" role="tabpanel" aria-labelledby="pt-{n}" hidden>\n{body}      <small>{src}</small>\n    </div>\n'
AR='<p class="orig" lang="ar-Latn">Allāhumma anfaʿnī bimā ʿallamtanī, wa ʿallimnī mā yanfaʿunī, wa zidnī ʿilmā.</p>\n'
SA='<p class="orig" lang="sa-Latn">Asato mā sad gamaya, tamaso mā jyotir gamaya, mṛtyor mā amṛtaṃ gamaya.</p>\n'
PI='<p class="orig" lang="pi">Sukhino vā khemino hontu, sabbe sattā bhavantu sukhitattā.</p>\n'
EN_PANELS = (panel(4,'      <p>So teach us to number our days, that we may get us a heart of wisdom.</p>\n','Psalm 90:12, from the Hebrew Bible. Translation: Jewish Publication Society, 1917.')
 + panel(5,'      <p>O Allah, benefit me with what You have taught me, teach me what will benefit me, and increase me in knowledge.</p>\n      '+AR,'A prayer of the Prophet Muhammad, recorded in Jami‘ at-Tirmidhi 3599 and Sunan Ibn Majah 251. Its last line echoes the Qur’an, Surah Ta-Ha 20:114.')
 + panel(6,'      <p>From the Unreal lead me to the Real.<br>From Darkness lead me to Light.<br>From Death lead me to Immortality.</p>\n      '+SA,'Brihadaranyaka Upanishad 1.3.28, a Hindu scripture. Translation from <cite>Selections from the Upanishads</cite>, 1904.')
 + panel(7,'      <p>May all beings be happy and safe.<br>May all beings be happy at heart.</p>\n      '+PI,'From the Metta Sutta (Sutta Nipata 1.8), the Buddha’s teaching on loving-kindness.'))
ES_PANELS = (panel(4,'      <p>Enséñanos de tal modo a contar nuestros días, que traigamos al corazón sabiduría.</p>\n','Salmo 90:12, de la Biblia hebrea. Traducción: Reina-Valera, 1909.')
 + panel(5,'      <p>Oh Dios, haz que me beneficie lo que me has enseñado, enséñame lo que me beneficie y auméntame en conocimiento.</p>\n      '+AR,'Una oración del profeta Mahoma, recogida en Jami‘ at-Tirmidhi 3599 y Sunan Ibn Majah 251. Su última línea recuerda el Corán, sura Ta-Ha 20:114. Traducción nuestra.')
 + panel(6,'      <p>Llévame de lo irreal a lo real.<br>Llévame de la oscuridad a la luz.<br>Llévame de la muerte a la inmortalidad.</p>\n      '+SA,'Brihadaranyaka Upanishad 1.3.28, una escritura hindú. Traducción nuestra.')
 + panel(7,'      <p>Que todos los seres sean felices y estén a salvo.<br>Que todos los seres tengan paz en el corazón.</p>\n      '+PI,'Del Metta Sutta (Sutta Nipata 1.8), la enseñanza del Buda sobre la bondad amorosa. Traducción nuestra.'))
CSS = '.prayer .orig{font:italic 400 17px/1.5 var(--sans);color:#c6d0de;margin:-.2em 0 0}\n'
