import streamlit as st
st.set_page_config(page_title="информация про автора", layout="wide")
st.title(" небольшая информация про автора")
tab1,tab2,tab3,tab4,tab5,tab6 = st.tabs (["хобби","мои игры","фильмы","животные","страны которые хочу поситить",  "музыка"])

with tab1:
    st.title("не добро пожаловать в мои хобби")    
    st.markdown("ну я в свободное время пытаюсь огородиться от всех потому шо все люди для меня по своему дебилы и играю в доту например если нет света смотрю тикток так же хожу регулярно в зал вот с сентербя 26 года")

with tab2:
    st.title("не добро пожаловать в мои игры")
    st.markdown("мои любимые игры") 
    st.markdown("ну прост потому шо так и есть ток форт скатился а так отак от")
    st.link_button("Dota 2", "https://dota2.com", use_container_width=True)
    st.link_button("CS2", "https://counter-strike.net", use_container_width=True)
    st.link_button("Fortnite", "https://fortnite.com", use_container_width=True)
   

with tab3:
    st.title("не добро пожаловать в фильмы")
    st.markdown("вообще я фильмы не смотрю и не люблю их смотреть хз тип для меня дома одному скучно и не интересно смотреть ну а если в кино идти я ток за")

with tab4:
    st.title("тема животные")
    st.markdown("ну про животных ничего не могу сказать был кот в 13 году и убежал короч и больше не было котов собачек и тд но очень хочу себе кота")
    st.image("https://knife.media/kot-po-klichke-eksklyuziv-iz-novosibirska-vozglavil-rejting-samyh-krasivyh-kotov-mira/", width=300)

with tab5:
    st.title("страны мечт")
    st.markdown("ну я б хотел посетить Китай,Германию,Америку,Велекобританию,Испанию та прыкыньте тип который был в дубае неделю ни разу в жизни не был в Германии или Испании но был в Черногории и Сербии а ну и Хорватии так же в Боснии Герцоговине ну то такое личное но я оч хочу побывать в Испании или Германии")

with tab6:
    st.title("музыка")
    st.markdown("ну вообще я сдвг тип и я слушаю музыку например когда играю в доту или учусь то есть настолько я сдвг ну еще слушаю в зале конечно же и в путишествиях")
    st.markdown("МОИ ЛЮБИМЫЕ ТРЕКИ")
    st.link_button("НФС", "https://soundcloud.com/eclipsemediastarz/nfs", use_container_width=True)
    st.link_button("VOZMI NOJ (Speed Up)", "https://soundcloud.com/hellblade-music/vozmi-noj-speed-up", use_container_width=True)
    st.link_button("жених и невеста", "https://soundcloud.com/xdx3xd/jenixandnevesta", use_container_width=True)
    st.link_button("repeat by ɖʝ ʐʊք ʀǟɨɨɨ", "https://soundcloud.com/xdx3xd/repeat", use_container_width=True)