# -*- coding: utf-8 -*-
"""
تطبيق أندرويد: وادي المعرفة (Wadi Al-Maarifa)
مبني بإطار Kivy ليتوافق مباشرة مع Buildozer لإنتاج APK / AAB.
يتضمن:
- تهيئة النص العربي (arabic_reshaper + python-bidi) للعرض السليم على أندرويد.
- المناطق الأربع (40 مهمة متدرجة: سهل 1-3، متوسط 4-7، صعب 8-10).
- تكيّف تلقائي حسب الفئة العمرية: البراعم (6-7)، المستكشفين (8-9)، الروّاد (10-12).
- تسمية البطل والروبوت المساعد + نظام الألبسة وبذور المعرفة الأربع.
- مساعدة الأولياء وركن التقدم وحفظ تلقائي بصيغة JSON.
"""

import json
import os

from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput

try:
    import arabic_reshaper
    from bidi.algorithm import get_display

    def ar(text):
        if not text:
            return ""
        lines = str(text).split("\n")
        fixed = [get_display(arabic_reshaper.reshape(line)) for line in lines]
        return "\n".join(fixed)
except Exception:
    def ar(text):
        return str(text)


Window.clearcolor = (0.96, 0.95, 0.90, 1)


def get_missions_data(age_level):
    """إرجاع بنك المهام الأربعين مع تكييف الأرقام حسب الفئة العمرية."""
    if age_level == "1":
        w1, w2 = 3, 2
        b1, b2 = 2, 3
        tot_t, unr_t = 7, 2
        r_f, p_f = 2, 4
        beds, each_w = 3, 2
        comp, c_beds = 8, 2
        tank, ta, tb = 10, 3, 2
        fr_tot, fr_grp = 6, 2

        m1, m2 = 2, 1
        a1, a2 = 3, 2
        pr1, pr2 = 3, 2
        pl, pc = 2, 3
        tg_r, cr_r = 5, 3
        wal, wa, wb = 10, 4, 2
        jars, shv = 6, 2
        base_c, mult = 2, 2
        bud, opt1, opt2 = 8, 7, 10
        lvs, tbls = 8, 2

        st1, st2 = 3, 2
        sd, rd = 2, 3
        h1, h2 = 8, 5
        d1, d2 = 2, 3
        lgs, kme = 2, 4
        th, tl = 18, 12
        tm, wk = 10, 6
        stn, kms = 2, 5

        pt1, pt2 = 3, 2
        y1, y2 = 10, 4
        br1, br2 = 5, 4
        ar_r, ar_c = 2, 3
        sc_o, sc_n = 6, 3
        pgs, chs = 8, 2
    elif age_level == "2":
        w1, w2 = 6, 4
        b1, b2 = 5, 4
        tot_t, unr_t = 15, 4
        r_f, p_f = 3, 5
        beds, each_w = 4, 3
        comp, c_beds = 12, 3
        tank, ta, tb = 30, 9, 7
        fr_tot, fr_grp = 15, 3

        m1, m2 = 4, 3
        a1, a2 = 6, 5
        pr1, pr2 = 7, 6
        pl, pc = 3, 4
        tg_r, cr_r = 10, 6
        wal, wa, wb = 20, 8, 5
        jars, shv = 12, 3
        base_c, mult = 3, 2
        bud, opt1, opt2 = 15, 14, 18
        lvs, tbls = 18, 3

        st1, st2 = 6, 4
        sd, rd = 4, 3
        h1, h2 = 18, 11
        d1, d2 = 4, 5
        lgs, kme = 3, 5
        th, tl = 28, 19
        tm, wk = 24, 15
        stn, kms = 3, 6

        pt1, pt2 = 6, 5
        y1, y2 = 50, 20
        br1, br2 = 15, 12
        ar_r, ar_c = 3, 5
        sc_o, sc_n = 18, 9
        pgs, chs = 18, 3
    else:
        w1, w2 = 12, 8
        b1, b2 = 9, 7
        tot_t, unr_t = 28, 9
        r_f, p_f = 4, 6
        beds, each_w = 4, 6
        comp, c_beds = 20, 4
        tank, ta, tb = 90, 28, 24
        fr_tot, fr_grp = 32, 4

        m1, m2 = 7, 5
        a1, a2 = 11, 8
        pr1, pr2 = 15, 13
        pl, pc = 4, 6
        tg_r, cr_r = 25, 16
        wal, wa, wb = 50, 19, 14
        jars, shv = 24, 4
        base_c, mult = 5, 3
        bud, opt1, opt2 = 30, 27, 34
        lvs, tbls = 36, 4

        st1, st2 = 12, 8
        sd, rd = 5, 2
        h1, h2 = 45, 27
        d1, d2 = 8, 7
        lgs, kme = 4, 7
        th, tl = 36, 21
        tm, wk = 60, 38
        stn, kms = 4, 8

        pt1, pt2 = 14, 9
        y1, y2 = 120, 75
        br1, br2 = 45, 35
        ar_r, ar_c = 4, 7
        sc_o, sc_n = 48, 17
        pgs, chs = 36, 4

    def num_opts(ans):
        vals = sorted(list({ans, ans + 2, max(1, ans - 1)}))
        if len(vals) < 3:
            vals = [ans, ans + 1, ans + 3]
        return [str(v) for v in vals], str(ans)

    o_w, a_w = num_opts(w1 + w2)
    o_b, a_b = num_opts(b1 + b2)
    o_t, a_t = num_opts(tot_t - unr_t)
    o_rf, a_rf = num_opts(r_f * p_f)
    o_bw, a_bw = num_opts(beds * each_w)
    o_cp, a_cp = num_opts(comp // c_beds)
    o_tk, a_tk = num_opts(tank - (ta + tb))
    o_fr, a_fr = num_opts(fr_tot // fr_grp)

    o_mk, a_mk = num_opts(m1 + m2)
    o_ap, a_ap = num_opts(a1 + a2)
    o_pr, a_pr = num_opts(pr1 + pr2)
    o_pl, a_pl = num_opts(pl * pc)
    o_tg, a_tg = num_opts(tg_r - cr_r)
    o_wl, a_wl = num_opts(wal - (wa + wb))
    o_jr, a_jr = num_opts(jars // shv)
    o_sc, a_sc = num_opts(base_c * mult)
    o_bd, a_bd = num_opts(bud - opt1)
    o_lv, a_lv = num_opts(lvs // tbls)

    o_st, a_st = num_opts(st1 + st2)
    o_dy, a_dy = num_opts(sd + rd)
    o_ht, a_ht = num_opts(h1 - h2)
    o_dt, a_dt = num_opts(d1 + d2)
    o_lg, a_lg = num_opts(lgs * kme)
    o_th, a_th = num_opts(th - tl)
    o_tm, a_tm = num_opts(tm - wk)
    o_sn, a_sn = num_opts(stn * kms)

    o_pt, a_pt = num_opts(pt1 + pt2)
    o_yr, a_yr = num_opts(y1 - y2)
    o_br, a_br = num_opts(br1 + br2)
    o_ar, a_ar = num_opts(ar_r * ar_c)
    o_so, a_so = num_opts(sc_o + sc_n)
    o_pg, a_pg = num_opts(pgs // chs)

    return {
        "field": [
            {"num": 1, "title": "صحوة الحقل الشمسي", "q": f"سقينا الصف الأول بـ {w1} وحدات ماء والثاني بـ {w2} وحدات. كم وحدة في المجموع؟", "opts": o_w, "ans": a_w, "hint": f"اجمع {w1} + {w2}.", "goal": "جمع كميات الري البسيطة", "pq": f"لو أضفنا {w1} ثم {w2}، كم يصبح المجموع؟"},
            {"num": 2, "title": "شمسٌ وظلّ", "q": f"تفتّح صباحاً {b1} براعم وظهراً {b2} براعم إضافية. كم برعماً أصبح في المجموع؟", "opts": o_b, "ans": a_b, "hint": f"اجمع {b1} + {b2}.", "goal": "الجمع في سياق زراعي", "pq": f"كم يصبح العدد إذا أضفنا {b2} إلى {b1}؟"},
            {"num": 3, "title": "حصاد الأرقام الأولى", "q": f"قطفنا {tot_t} حبات طماطم، ووجدنا {unr_t} غير ناضجة. كم حبة ناضجة بقيت؟", "opts": o_t, "ans": a_t, "hint": f"اطرح {unr_t} من {tot_t}.", "goal": "الطرح لإيجاد المتبقي", "pq": f"إذا أبعدنا {unr_t} من {tot_t}، كم يتبقى؟"},
            {"num": 4, "title": "صفوف متساوية", "q": f"زرعنا {r_f} صفوف متساوية، في كل صف {p_f} شتلات. كم شتلة في الحقل؟", "opts": o_rf, "ans": a_rf, "hint": f"اضرب {r_f} × {p_f}.", "goal": "فهم الضرب كصفوف متساوية", "pq": f"كم شتلة في {r_f} صفوف بكل صف {p_f}؟"},
            {"num": 5, "title": "لغز الأوراق الذابلة", "q": f"نسقي {beds} أحواض بالتنقيط، وكل حوض يحتاج {each_w} لترات. كم لتراً نحتاج؟", "opts": o_bw, "ans": a_bw, "hint": f"احسب {beds} × {each_w}.", "goal": "حساب كمية الري لعدة أحواض", "pq": f"إذا أخذ كل حوض {each_w} لترات ولدينا {beds} أحواض، كم المجموع؟"},
            {"num": 6, "title": "تقويم الفصول الأربعة", "q": "أي محصول يفضل الأجواء الدافئة المشمسة؟", "opts": ["البطيخ", "الثلج", "الصخور"], "ans": "البطيخ", "hint": "البطيخ محصول صيفي يحب الدفء.", "goal": "ربط المحاصيل بالمناخ", "pq": "أي خيار هو فاكهة صيفية؟"},
            {"num": 7, "title": "سماد الطبيعة", "q": f"لدينا {comp} كجم سماد طبيعي نوزعها بالتساوي على {c_beds} أحواض. كم كجم لكل حوض؟", "opts": o_cp, "ans": a_cp, "hint": f"قسّم {comp} على {c_beds}.", "goal": "القسمة المتساوية لتوزيع الموارد", "pq": f"كم يأخذ كل حوض إذا قسمنا {comp} على {c_beds}؟"},
            {"num": 8, "title": "ميزانية خزان الري", "q": f"في الخزان {tank} لترات. استهلكنا {ta} لترات ثم {tb} لترات. كم لتراً بقي؟", "opts": o_tk, "ans": a_tk, "hint": f"اجمع {ta}+{tb} ثم اطرح من {tank}.", "goal": "إدارة ميزانية الماء بخطوتين", "pq": f"كم بقي من {tank} بعد صرف {ta + tb}؟"},
            {"num": 9, "title": "حماية المحصول بذكاء", "q": "حشرات ضارة تضر بالأوراق؛ ما الحل الزراعي الآمن؟", "opts": ["حشرات نافعة كالدعسوقة", "حرق المحصول", "إغراق التربة بالملح"], "ans": "حشرات نافعة كالدعسوقة", "hint": "نحمي النبات دون إيذاء البيئة.", "goal": "الحلول البيئية المستدامة", "pq": "أي حل يحمي النبات ولا يدمّر التربة؟"},
            {"num": 10, "title": "مهرجان الحصاد الكبير", "q": f"جمعنا {fr_tot} سلة فاكهة نوزعها بالتساوي على {fr_grp} مجموعات. كم سلة لكل مجموعة؟", "opts": o_fr, "ans": a_fr, "hint": f"قسّم {fr_tot} على {fr_grp}.", "goal": "القسمة المتساوية في الختام", "pq": f"كم تأخذ كل مجموعة من {fr_tot} سلة؟"},
        ],
        "kitchen": [
            {"num": 1, "title": "فطور «نَبْض» والضيوف", "q": f"بكوب القياس وضعنا {m1} أكواب حليب و {m2} أكواب عصير. كم كوباً في المجموع؟", "opts": o_mk, "ans": a_mk, "hint": f"اجمع {m1} + {m2}.", "goal": "جمع الكميات بالكوب", "pq": f"كم يصبح المجموع عند جمع {m1} و {m2}؟"},
            {"num": 2, "title": "قائمة السوق المصورة", "q": f"في السلة {a1} حبات موز و {a2} حبات برتقال. كم حبة فاكهة في السلة؟", "opts": o_ap, "ans": a_ap, "hint": f"اجمع {a1} + {a2}.", "goal": "عدّ وجمع عناصر السلة", "pq": f"اجمع {a1} + {a2}."},
            {"num": 3, "title": "دفع ثمن الفواكه", "q": f"سعر سلة الفراولة {pr1} عملات وسلة التين {pr2} عملات. كم ندفع معاً؟", "opts": o_pr, "ans": a_pr, "hint": f"اجمع {pr1} + {pr2}.", "goal": "حساب مجموع الأسعار", "pq": f"كم ثمن السلتين معاً؟"},
            {"num": 4, "title": "ترتيب خطوات الوصفة", "q": f"جهّزنا {pl} أطباق، في كل طبق {pc} شرائح خيار. كم شريحة في المجموع؟", "opts": o_pl, "ans": a_pl, "hint": f"اضرب {pl} × {pc}.", "goal": "حساب إجمالي الحصص", "pq": f"احسب {pl} × {pc}."},
            {"num": 5, "title": "الميزان الذكي", "q": f"نحتاج {tg_r} كجم أرز، ولدينا {cr_r} كجم. كم كجم نحتاج إضافته؟", "opts": o_tg, "ans": a_tg, "hint": f"اطرح {cr_r} من {tg_r}.", "goal": "إكمال الوزن المطلوب بالطرح", "pq": f"كم نضيف على {cr_r} لنصل إلى {tg_r}؟"},
            {"num": 6, "title": "الباقي في السوق", "q": f"معك {wal} عملة. اشتريت خبزاً بـ {wa} وجبناً بـ {wb}. كم عملة تبقى معك؟", "opts": o_wl, "ans": a_wl, "hint": f"اجمع {wa}+{wb} ثم اطرح من {wal}.", "goal": "حساب الباقي بعد الشراء", "pq": f"كم يتبقى من {wal} بعد دفع {wa + wb}؟"},
            {"num": 7, "title": "تنظيم خزانة المطبخ", "q": f"نريد توزيع {jars} برطمانات بالتساوي على {shv} رفوف. كم برطماناً على كل رف؟", "opts": o_jr, "ans": a_jr, "hint": f"قسّم {jars} على {shv}.", "goal": "التقسيم المتساوي للترتيب", "pq": f"كم برطماناً على كل رف؟"},
            {"num": 8, "title": "تعديل المقادير للضيوف", "q": f"وصفة شخصين تحتاج {base_c} أكواب مرق، ونريد {mult} أضعاف الكمية. كم كوباً نحتاج؟", "opts": o_sc, "ans": a_sc, "hint": f"اضرب {base_c} × {mult}.", "goal": "مضاعفة المقادير", "pq": f"احسب {base_c} × {mult}."},
            {"num": 9, "title": "التسوّق بميزانية محدودة", "q": f"الميزانية {bud} عملة، واخترنا سلة صحية بـ {opt1} عملة. كم عملة وفّرنا؟", "opts": o_bd, "ans": a_bd, "hint": f"اطرح {opt1} من {bud}.", "goal": "حساب الوفورات من الميزانية", "pq": f"كم يتبقى من {bud}؟"},
            {"num": 10, "title": "وليمة الوادي", "q": f"لدينا {lvs} رغيفاً نوزعها بالتساوي على {tbls} موائد. كم رغيفاً على كل مائدة؟", "opts": o_lv, "ans": a_lv, "hint": f"قسّم {lvs} على {tbls}.", "goal": "توزيع الحصص بالتساوي", "pq": f"كم رغيفاً على كل مائدة؟"},
        ],
        "oasis": [
            {"num": 1, "title": "البوصلة الأولى", "q": f"سرنا شرقاً {st1} خطوات ثم {st2} خطوات. كم خطوة في المجموع؟", "opts": o_st, "ans": a_st, "hint": f"اجمع {st1} + {st2}.", "goal": "جمع خطوات المسار", "pq": f"اجمع {st1} + {st2}."},
            {"num": 2, "title": "طقس اليوم", "q": f"في أسبوع قصير كانت هناك {sd} أيام مشمسة و {rd} أيام ممطرة. كم يوماً في المجموع؟", "opts": o_dy, "ans": a_dy, "hint": f"اجمع {sd} + {rd}.", "goal": "عدّ أيام الطقس", "pq": f"اجمع {sd} + {rd}."},
            {"num": 3, "title": "أشكال سطح الأرض", "q": f"تلة ارتفاعها {h1} متراً وصخرة ارتفاعها {h2} متراً. ما الفرق بينهما؟", "opts": o_ht, "ans": a_ht, "hint": f"اطرح {h2} من {h1}.", "goal": "إيجاد الفرق بين ارتفاعين", "pq": f"كم يزيد {h1} عن {h2}؟"},
            {"num": 4, "title": "تتبع المسار بالبوصلة", "q": f"سرنا شمالاً {d1} كم ثم شرقاً {d2} كم. كم كيلومتراً قطعنا؟", "opts": o_dt, "ans": a_dt, "hint": f"اجمع {d1} + {d2}.", "goal": "حساب المسافة المقطوعة", "pq": f"اجمع {d1} + {d2}."},
            {"num": 5, "title": "الرياح والسحب ودورة الماء", "q": "عندما تسخّن الشمس ماء البحر، ماذا يحدث للماء؟", "opts": ["يتبخر ويصعد ليكوّن السحب", "يتحول لصخور", "يختفي للأبد"], "ans": "يتبخر ويصعد ليكوّن السحب", "hint": "حرارة الشمس تحوّل الماء إلى بخار يصعد للأعلى.", "goal": "فهم التبخر في دورة الماء", "pq": "ماذا يحدث للماء الدافئ في الطبيعة؟"},
            {"num": 6, "title": "خريطة الواحة والبيئات", "q": f"قمنا بـ {lgs} جولات، في كل جولة {kme} كم. كم كيلومتراً في المجموع؟", "opts": o_lg, "ans": a_lg, "hint": f"اضرب {lgs} × {kme}.", "goal": "حساب المسافة الكلية", "pq": f"احسب {lgs} × {kme}."},
            {"num": 7, "title": "قراءة مقياس الحرارة", "q": f"الحرارة ظهراً {th}° وليلاً {tl}°. ما الفرق بينهما؟", "opts": o_th, "ans": a_th, "hint": f"اطرح {tl} من {th}.", "goal": "حساب الفرق الحراري", "pq": f"كم الفرق بين {th} و {tl}؟"},
            {"num": 8, "title": "مسار الخريطة المركّب", "q": f"المسار الكامل {tm} كم، وقطعنا {wk} كم. كم كيلومتراً تبقى؟", "opts": o_tm, "ans": a_tm, "hint": f"اطرح {wk} من {tm}.", "goal": "حساب المسافة المتبقية", "pq": f"كم يتبقى من {tm} بعد قطع {wk}؟"},
            {"num": 9, "title": "توقع تغيّر الطقس", "q": "رياح تشتد وسحب داكنة قبل رحلة طويلة؛ ما التصرف الأفضل؟", "opts": ["تجهيز ملابس واقية أو تأجيل الرحلة", "الركض نحو المنحدرات", "إلقاء البوصلة"], "ans": "تجهيز ملابس واقية أو تأجيل الرحلة", "hint": "السلامة والاستعداد المسبق من صفات الرحالة.", "goal": "اتخاذ قرار آمن حسب الطقس", "pq": "كيف نحمي أنفسنا عند تغيّر الطقس؟"},
            {"num": 10, "title": "مراقب الأفق الأعظم", "q": f"نمرّ على {stn} محطات، وبين كل محطة وأخرى {kms} كم. ما المسافة الإجمالية؟", "opts": o_sn, "ans": a_sn, "hint": f"احسب {stn} × {kms}.", "goal": "حساب مسافة رحلة الرصد", "pq": f"اضرب {stn} × {kms}."},
        ],
        "ruins": [
            {"num": 1, "title": "فرشاة الأثر الأول", "q": f"وجدنا {pt1} قطع فخارية ثم {pt2} قطع. كم قطعة في المجموع؟", "opts": o_pt, "ans": a_pt, "hint": f"اجمع {pt1} + {pt2}.", "goal": "عدّ وجمع القطع الأثرية", "pq": f"اجمع {pt1} + {pt2}."},
            {"num": 2, "title": "حكاية الجدّ «غيث»", "q": "«تعاون أهل القرية قديماً في حفر قناة ماء فاخضرّت حقولهم.» ما القيمة المستفادة؟", "opts": ["التعاون يصنع الخير", "الكسل يزرع الحقول", "الخلاف يبني القرى"], "ans": "التعاون يصنع الخير", "hint": "انظر إلى بداية القصة: تعاون أهل القرية!", "goal": "استخلاص القيمة الأخلاقية من القصة", "pq": "ما الذي ساعد أهل القرية؟"},
            {"num": 3, "title": "بطاقة الزمن الأولى", "q": f"شجرة عمرها {y1} سنة وأخرى عمرها {y2} سنة. بكم سنة تكبر الأولى الثانية؟", "opts": o_yr, "ans": a_yr, "hint": f"اطرح {y2} من {y1}.", "goal": "حساب الفرق الزمني", "pq": f"كم الفرق بين {y1} و {y2}؟"},
            {"num": 4, "title": "أدوات عبر الزمن", "q": "قديماً استخدموا «السراج الزيتي» للإضاءة ليلاً؛ ماذا نستخدم اليوم؟", "opts": ["المصباح الكهربائي", "الساقية", "البوصلة"], "ans": "المصباح الكهربائي", "hint": "السراج مصدر ضوء في الليل.", "goal": "تطور الأدوات عبر العصور", "pq": "ما الذي يضيء غرفتنا ليلاً اليوم؟"},
            {"num": 5, "title": "ترتيب الأحداث", "q": f"بناء الجسر استغرق {br1} سنوات وترميمه {br2} سنوات. كم مجموع السنوات؟", "opts": o_br, "ans": a_br, "hint": f"اجمع {br1} + {br2}.", "goal": "جمع الفترات الزمنية", "pq": f"اجمع {br1} + {br2}."},
            {"num": 6, "title": "فكّ الرموز اللغوية", "q": "«كان رحّالة الوادي يدوّنُ كل ما يشاهده.» ما معنى «يدوّنُ»؟", "opts": ["يكتبُ ويسجّلُ", "ينسى ويهملُ", "يمزّقُ"], "ans": "يكتبُ ويسجّلُ", "hint": "تذكّر دفتر الملاحظات لتسجيل المعلومات.", "goal": "استنتاج معنى الكلمة من السياق", "pq": "ماذا نفعل عندما نكتب في الدفتر؟"},
            {"num": 7, "title": "أسرار العمارة القديمة", "q": f"في الرواق {ar_r} صفوف، في كل صف {ar_c} أعمدة. كم عموداً في المجموع؟", "opts": o_ar, "ans": a_ar, "hint": f"احسب {ar_r} × {ar_c}.", "goal": "حساب الأعمدة في صفوف منتظمة", "pq": f"اضرب {ar_r} × {ar_c}."},
            {"num": 8, "title": "لغز الحضارة القديمة", "q": "أدلة الموقع: (قنوات ري + رحى لطحن القمح + مخازن حبوب). ماذا نستنتج؟", "opts": ["مجتمع زراعي منظم", "يعيشون في أعماق البحار", "لم يعرفوا الزراعة"], "ans": "مجتمع زراعي منظم", "hint": "اربط الأدلة الثلاثة: ريّ وقمح ومخازن.", "goal": "الاستنتاج التاريخي من الشواهد", "pq": "ماذا تدل عليه قنوات الري ومخازن الحبوب؟"},
            {"num": 9, "title": "السبب والنتيجة في التاريخ", "q": f"في المكتبة {sc_o} مخطوطة، وأضفنا {sc_n} مخطوطة مرممة. كم أصبح المجموع؟", "opts": o_so, "ans": a_so, "hint": f"اجمع {sc_o} + {sc_n}.", "goal": "جمع المخطوطات بعد الترميم", "pq": f"اجمع {sc_o} + {sc_n}."},
            {"num": 10, "title": "حارس السجل العتيق", "q": f"السجل {pgs} صفحة مقسمة بالتساوي على {chs} فصول. كم صفحة في كل فصل؟", "opts": o_pg, "ans": a_pg, "hint": f"قسّم {pgs} على {chs}.", "goal": "القسمة المتساوية لفصول السجل", "pq": f"كم صفحة في كل فصل من {chs}؟"},
        ],
    }


class WadiKivyApp(App):
    def build(self):
        self.title = "Wadi Al-Maarifa"
        self.save_path = os.path.join(self.user_data_dir, "wadi_save.json")
        self.state = {
            "player": "حارس الوادي",
            "robot": "نبض",
            "age": "1",
            "points": 0,
            "completed": {"field": [], "kitchen": [], "oasis": [], "ruins": []},
            "seeds": [],
            "parent_help": 0,
        }
        self.load_data()
        self.root_box = BoxLayout(orientation="vertical", padding=dp(12), spacing=dp(8))
        if not os.path.exists(self.save_path):
            self.show_setup_screen()
        else:
            self.show_hub_screen()
        return self.root_box

    def load_data(self):
        if os.path.exists(self.save_path):
            try:
                with open(self.save_path, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                self.state.update(loaded)
            except Exception:
                pass

    def save_data(self):
        try:
            with open(self.save_path, "w", encoding="utf-8") as f:
                json.dump(self.state, f, ensure_ascii=False, indent=2)
        except Exception:
            pass

    def make_btn(self, text, bg=(0.18, 0.49, 0.20, 1), height=dp(48), callback=None):
        btn = Button(
            text=ar(text),
            size_hint_y=None,
            height=height,
            background_normal="",
            background_color=bg,
            color=(1, 1, 1, 1),
            font_size=dp(16),
        )
        if callback:
            btn.bind(on_release=callback)
        return btn

    def make_lbl(self, text, size=dp(16), color=(0.12, 0.16, 0.14, 1), height=None):
        lbl = Label(
            text=ar(text),
            font_size=size,
            color=color,
            halign="center",
            valign="middle",
        )
        lbl.bind(size=lambda instance, val: setattr(instance, "text_size", (val[0], None)))
        if height:
            lbl.size_hint_y = None
            lbl.height = height
        return lbl

    def show_setup_screen(self):
        self.root_box.clear_widgets()
        self.root_box.add_widget(self.make_lbl("مرحباً بك في لعبة «وادي المعرفة»", dp(22), (0.11, 0.37, 0.13, 1), dp(45)))
        self.root_box.add_widget(self.make_lbl("أدخل اسمك واسم الروبوت المساعد واختر المستوى العمري:", dp(15), height=dp(35)))

        p_in = TextInput(hint_text=ar("اسم البطل"), multiline=False, size_hint_y=None, height=dp(44), halign="right")
        r_in = TextInput(hint_text=ar("اسم الروبوت (مثل: زين، برق)"), multiline=False, size_hint_y=None, height=dp(44), halign="right")
        self.root_box.add_widget(p_in)
        self.root_box.add_widget(r_in)

        def start_with_age(age_code):
            def _go(_):
                if p_in.text.strip():
                    self.state["player"] = p_in.text.strip()
                if r_in.text.strip():
                    self.state["robot"] = r_in.text.strip()
                self.state["age"] = age_code
                self.save_data()
                self.show_hub_screen()
            return _go

        self.root_box.add_widget(self.make_btn("البراعم (6 إلى 7 سنوات)", (0.22, 0.56, 0.24, 1), callback=start_with_age("1")))
        self.root_box.add_widget(self.make_btn("المستكشفين (8 إلى 9 سنوات)", (0.01, 0.47, 0.74, 1), callback=start_with_age("2")))
        self.root_box.add_widget(self.make_btn("الروّاد (10 إلى 12 سنة)", (0.56, 0.14, 0.67, 1), callback=start_with_age("3")))

    def show_hub_screen(self):
        self.root_box.clear_widgets()
        total_done = sum(len(v) for v in self.state["completed"].values())
        levels = {"1": "البراعم", "2": "المستكشفين", "3": "الروّاد"}
        header = (
            f"وادي المعرفة | البطل: {self.state['player']} | الروبوت: {self.state['robot']}\n"
            f"المستوى: {levels.get(self.state['age'])} | النقاط: {self.state['points']} | المهام: {total_done}/40 | البذور: {len(self.state['seeds'])}/4"
        )
        self.root_box.add_widget(self.make_lbl(header, dp(15), (0.11, 0.37, 0.13, 1), dp(55)))

        zones_meta = [
            ("field", "الحقل الشمسي (الزراعة والعلوم والحساب)", (0.18, 0.49, 0.20, 1)),
            ("kitchen", "مطبخ الوادي والسوق (الحياة اليومية والحساب)", (0.90, 0.32, 0.00, 1)),
            ("oasis", "واحة الخرائط والرياح (الجغرافيا والطقس)", (0.01, 0.47, 0.74, 1)),
            ("ruins", "ممر الآثار والقصص (التاريخ واللغة العربية)", (0.43, 0.30, 0.25, 1)),
        ]

        for z_key, z_label, color in zones_meta:
            done_c = len(self.state["completed"][z_key])
            self.root_box.add_widget(
                self.make_btn(
                    f"{z_label} [{done_c}/10]",
                    color,
                    dp(54),
                    callback=lambda _, k=z_key: self.show_zone_missions(k),
                )
            )

        self.root_box.add_widget(
            self.make_btn(
                "ركن الأولياء وتقرير التقدم",
                (0.35, 0.25, 0.55, 1),
                dp(46),
                callback=lambda _: self.show_parent_corner(),
            )
        )

    def show_zone_missions(self, z_key):
        self.root_box.clear_widgets()
        names = {
            "field": "الحقل الشمسي — قبعة القش والمئزر الزراعي",
            "kitchen": "مطبخ الوادي والسوق — سترة الطاهي وكوب القياس",
            "oasis": "واحة الخرائط والرياح — سترة الرحالة والبوصلة",
            "ruins": "ممر الآثار والقصص — عباءة المستكشف وبطاقة الزمن",
        }
        self.root_box.add_widget(self.make_lbl(names[z_key], dp(16), (0.11, 0.37, 0.13, 1), dp(42)))

        scroll = ScrollView()
        grid = BoxLayout(orientation="vertical", spacing=dp(6), size_hint_y=None)
        grid.bind(minimum_height=grid.setter("height"))

        missions = get_missions_data(self.state["age"])[z_key]
        done_list = self.state["completed"][z_key]

        for m in missions:
            num = m["num"]
            tier = "سهل" if num <= 3 else ("متوسط" if num <= 7 else "صعب")
            unlocked = (num == 1) or ((num - 1) in done_list)
            if num in done_list:
                status = "مكتملة"
                col = (0.18, 0.49, 0.20, 1)
            elif unlocked:
                status = "متاحة"
                col = (0.01, 0.47, 0.74, 1)
            else:
                status = "مقفلة"
                col = (0.55, 0.55, 0.55, 1)

            btn = self.make_btn(
                f"{num}. [{tier}] {m['title']} ({status})",
                col,
                dp(46),
                callback=(lambda _, mission=m: self.play_mission(z_key, mission)) if unlocked else None,
            )
            grid.add_widget(btn)

        scroll.add_widget(grid)
        self.root_box.add_widget(scroll)
        self.root_box.add_widget(self.make_btn("العودة إلى خريطة الوادي", (0.35, 0.35, 0.35, 1), dp(44), callback=lambda _: self.show_hub_screen()))

    def play_mission(self, z_key, mission):
        self.root_box.clear_widgets()
        wrong_count = {"n": 0}
        num = mission["num"]
        tier = "سهل" if num <= 3 else ("متوسط" if num <= 7 else "صعب")

        self.root_box.add_widget(self.make_lbl(f"المهمة {num} [{tier}]: {mission['title']}", dp(18), (0.11, 0.37, 0.13, 1), dp(40)))
        self.root_box.add_widget(self.make_lbl(mission["q"], dp(17), height=dp(90)))
        feedback = self.make_lbl(f"[{self.state['robot']}]: اختر الإجابة الصحيحة!", dp(15), (0.15, 0.30, 0.50, 1), dp(55))
        self.root_box.add_widget(feedback)

        def check_answer(chosen):
            def _on_press(_):
                if chosen == mission["ans"]:
                    pts = 10 if num <= 3 else (15 if num <= 7 else 25)
                    if num not in self.state["completed"][z_key]:
                        self.state["completed"][z_key].append(num)
                    self.state["points"] += pts
                    seed_names = {
                        "field": "بذرة الشمس والنمو",
                        "kitchen": "بذرة الغذاء والتدبير",
                        "oasis": "بذرة الأفق والرياح",
                        "ruins": "بذرة الحكمة والتاريخ",
                    }
                    if len(self.state["completed"][z_key]) == 10 and seed_names[z_key] not in self.state["seeds"]:
                        self.state["seeds"].append(seed_names[z_key])
                    self.save_data()
                    self.show_zone_missions(z_key)
                else:
                    wrong_count["n"] += 1
                    feedback.text = ar(f"[{self.state['robot']}]: تلميح: {mission['hint']}")
                    if wrong_count["n"] >= 2:
                        self.open_parent_help_popup(mission)
            return _on_press

        for opt in mission["opts"]:
            self.root_box.add_widget(self.make_btn(opt, (0.01, 0.47, 0.74, 1), dp(50), callback=check_answer(opt)))

        self.root_box.add_widget(
            self.make_btn("طلب مساعدة الأولياء", (0.56, 0.14, 0.67, 1), dp(44), callback=lambda _: self.open_parent_help_popup(mission))
        )
        self.root_box.add_widget(
            self.make_btn("رجوع للمهام", (0.40, 0.40, 0.40, 1), dp(42), callback=lambda _: self.show_zone_missions(z_key))
        )

    def open_parent_help_popup(self, mission):
        self.state["parent_help"] += 1
        self.save_data()
        box = BoxLayout(orientation="vertical", padding=dp(12), spacing=dp(8))
        msg = (
            f"الهدف التعليمي: {mission['goal']}\n\n"
            f"سؤال توجيهي لطفلك دون كشف الحل:\n«{mission['pq']}»"
        )
        box.add_widget(self.make_lbl(msg, dp(15), (1, 1, 1, 1)))
        close_btn = self.make_btn("إغلاق البطاقة", (0.18, 0.49, 0.20, 1), dp(42))
        box.add_widget(close_btn)
        popup = Popup(title=ar("بطاقة مساعدة الأولياء"), content=box, size_hint=(0.9, 0.55))
        close_btn.bind(on_release=popup.dismiss)
        popup.open()

    def show_parent_corner(self):
        self.root_box.clear_widgets()
        levels = {"1": "البراعم (6-7)", "2": "المستكشفين (8-9)", "3": "الروّاد (10-12)"}
        report = (
            f"ركن الأولياء وتقرير التقدم\n"
            f"البطل: {self.state['player']} | الروبوت: {self.state['robot']}\n"
            f"المستوى الحالي: {levels.get(self.state['age'])}\n"
            f"النقاط: {self.state['points']} | البذور: {len(self.state['seeds'])}/4\n"
            f"مرات طلب مساعدة الأولياء: {self.state['parent_help']}"
        )
        self.root_box.add_widget(self.make_lbl(report, dp(15), height=dp(150)))

        def set_age(code):
            def _set(_):
                self.state["age"] = code
                self.save_data()
                self.show_parent_corner()
            return _set

        self.root_box.add_widget(self.make_btn("تغيير المستوى إلى: البراعم (6-7)", (0.22, 0.56, 0.24, 1), dp(44), callback=set_age("1")))
        self.root_box.add_widget(self.make_btn("تغيير المستوى إلى: المستكشفين (8-9)", (0.01, 0.47, 0.74, 1), dp(44), callback=set_age("2")))
        self.root_box.add_widget(self.make_btn("تغيير المستوى إلى: الروّاد (10-12)", (0.56, 0.14, 0.67, 1), dp(44), callback=set_age("3")))
        self.root_box.add_widget(self.make_btn("العودة إلى الخريطة الرئيسية", (0.35, 0.35, 0.35, 1), dp(44), callback=lambda _: self.show_hub_screen()))


if __name__ == "__main__":
    WadiKivyApp().run()
