from ext import app, db
from models import Anime, User

with app.app_context():
    db.drop_all()
    db.create_all()

    admin = User(username="admin", password="Betty.bought.abit.of.butter", role="Admin")
    admin.create()


    initial_animes = [
        Anime(
            title="Jujutsu Kaisen", release_year=2020, image="jjk.jpg",
            description_en="A boy swallows a cursed talisman - the finger of a demon - and becomes cursed himself. He enters a shaman's school to find all the demon's body parts.",
            description_ka="ბიჭი ყლაპავს დაწყევლილ თილისმას - დემონის თითს - და თავადაც იწყევლება. ის შედის ჯადოქრების სკოლაში დემონის სხეულის ყველა ნაწილის საპოვნელად.",
            description_ja="驚異的な身体能力を持つ高校生・虎杖悠仁が、特級呪物「両面宿儺の指」を喰らったことで呪いの世界へ足を踏み入れる。"
        ),
        Anime(
            title="Spirited Away", release_year=2001, image="Spirited Away.jpg",
            description_en="A young girl wanders into a world ruled by gods, witches, and spirits, where humans are changed into beasts.",
            description_ka="პატარა გოგონა ხვდება ღმერთების, ჯადოქრებისა და სულების სამყაროში, სადაც ადამიანები ცხოველებად იქცევიან.",
            description_ja="10歳の少女・千尋が、神々の集う不思議な世界に迷い込み、生き抜くために働くスタジオジブリの名作。"
        ),
        Anime(
            title="A Silent Voice", release_year=2016, image="Silent Voice.jpg",
            description_en="A young man craves redemption after bullying a deaf girl in elementary school, searching for forgiveness.",
            description_ka="ახალგაზრდა ბიჭი ეძებს გამოსყიდვას და პატიებას მას შემდეგ, რაც დაწყებით სკოლაში ყრუ გოგონას აბულინგებდა.",
            description_ja="元ガキ大将の少年・石田将也が、小学校時代にイジメてしまった聴覚障害を持つ少女・西宮硝子との再会を通じて変わっていく物語。"
        ),
        Anime(
            title="Hunter x Hunter", release_year=2011, image="HxH.jpg",
            description_en="Gon Freecss sets out on a journey to become a Hunter and find his long-lost legendary father.",
            description_ka="გონ ფრიკსი მიემგზავრება სამოგზაუროდ, რათა გახდეს მონადირე და იპოვოს თავისი ლეგენდარული მამა.",
            description_ja="主人公のゴンが、生き別れた父親に会うため、過酷なハンター試験に挑む王道冒険アクション。"
        ),
        Anime(
            title="One Piece", release_year=1999, image="one piece.jpg",
            description_en="Monkey D. Luffy and his straw hat pirate crew sail across the seas to discover the ultimate treasure.",
            description_ka="მანკი დ. ლუფი და მისი მეკობრეების გუნდი მიცურავენ ზღვებში უდიდესი განძის, ვან პისის საპოვნელად.",
            description_ja="海賊王を目指す少年ルフィが仲間と共に大いなる航路を進む、日本を代表する大人気作。"
        ),
        Anime(
            title="JoJo's Bizarre Adventure", release_year=2012, image="JOJO.jpg",
            description_en="The mysterious and action-packed chronicle of the Joestar bloodline fighting evil across generations.",
            description_ka="ჯოესტარების საგვარეულოს მისტიკური ქრონიკა, სადაც თაობები ებრძვიან ზებუნებრივ ბოროტებას.",
            description_ja="ジョースター一族と宿敵・DIOらの世代を超えた熱い宿命のバトルを描く。"
        ),
        Anime(
            title="Tokyo Ghoul", release_year=2014, image="tokyo ghoul.jpg",
            description_en="A Tokyo college student is attacked by a ghoul, turning into a half-ghoul hybrid caught between two worlds.",
            description_ka="ტოკიოელი სტუდენტი ხდება გულის თავდასხმის მსხვერპლი, რის შემდეგაც იქცევა ნახევრად გულად და უწევს ორ სამყაროს შორის ცხოვრება.",
            description_ja="人肉を喰らう怪人「喰種（グール）」が潜む東京で、半喰種になってしまった青年の苦悩と戦い。"
        ),
        Anime(
            title="Demon Slayer (KNY)", release_year=2019, image="KNY.jpg",
            description_en="Tanjiro Kamado fights demons to find a cure for his sister Nezuko, who was turned into a demon.",
            description_ka="ტანჯირო კამადო ებრძვის დემონებს, რათა იპოვოს წამალი თავისი დის, ნეზუკოს გამოსაჯანმრთელებლად.",
            description_ja="家族を惨殺され、鬼化してしまった妹を人間に戻すため、少年は「鬼殺隊」の道へ進む。"
        )
    ]

    for anime in initial_animes:
        anime.create()

    print("successfully updated")