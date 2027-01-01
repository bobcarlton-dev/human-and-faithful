# Voices list on the home page. block(lang) -> the <div class="voices"> ... </div>
V = {
'en': [("The world does not need an artificial intelligence that diminishes humanity.","Pope Leo XIV","To Catholic legislators, August 2026"),
       ("AI must be directed by a moral vision.","Mohammed Gamal Abdelnour","Muslim theologian, Al-Azhar University and the Centre for Muslim-Christian Studies, Oxford"),
       ("In my work, I strive to help the humans become more human.","Rabbi Sharon Brous","Speaking to AI developers"),
       ("Without freedom-of-attention, there is no true freedom-of-intention.","Peter D. Hershock","Buddhist philosopher"),
       ("There’s nothing artificial about AI.","Fei-Fei Li","Stanford computer scientist"),
       ("The tech industry does not decide everything alone, and pushback can change outcomes.","Mackenzie Roberts","Mvskoke organizer who helped stop a data center")],
'es': [("El mundo no necesita una inteligencia artificial que disminuya a la humanidad.","Papa León XIV","A legisladores católicos, agosto de 2026"),
       ("La IA debe estar guiada por una visión moral.","Mohammed Gamal Abdelnour","Teólogo musulmán, Universidad de Al-Azhar y Centro de Estudios Musulmano-Cristianos de Oxford"),
       ("En mi trabajo, me esfuerzo por ayudar a los humanos a ser más humanos.","Rabina Sharon Brous","Hablando a desarrolladores de IA"),
       ("Sin libertad de atención, no hay verdadera libertad de intención.","Peter D. Hershock","Filósofo budista"),
       ("La IA no tiene nada de artificial.","Fei-Fei Li","Científica de la computación de Stanford"),
       ("La industria tecnológica no lo decide todo sola, y la resistencia puede cambiar los resultados.","Mackenzie Roberts","Activista mvskoke que ayudó a detener un centro de datos")],
}
def block(lang):
    figs = ''.join(f'\n      <figure><blockquote>{q}</blockquote><figcaption><b>{n}</b><span>{r}</span></figcaption></figure>' for q, n, r in V[lang])
    return f'<div class="voices">{figs}\n    </div>'
