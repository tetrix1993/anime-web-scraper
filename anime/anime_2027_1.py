from anime.main_download import MainDownload, NewsTemplate, NewsTemplate2
from anime.constants import HTTP_HEADER_USER_AGENT
from datetime import datetime, timedelta
from bs4 import BeautifulSoup
import os


# Winter 2027 Anime
class Winter2027AnimeDownload(MainDownload):
    season = "2027-1"
    season_name = "Winter 2027"
    folder_name = '2027-1'

    def __init__(self):
        super().__init__()


# Arafoo Kenja no Isekai Seikatsu Nikki
class ArafoKenjaDownload(Winter2027AnimeDownload, NewsTemplate2):
    title = 'Arafoo Kenja no Isekai Seikatsu Nikki'
    keywords = [title, "The Diary of a Middle-Aged Sage's Carefree Life in Another World", 'arafokenja']
    website = 'https://arafo-kenja.com/'
    twitter = 'arafokenja'
    hashtags = ['アラフォー賢者', 'arafokenja']
    folder_name = 'arafokenja'

    PAGE_PREFIX = website
    FINAL_EPISODE = 13
    IMAGES_PER_EPISODE = 6

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        try:
            soup = self.get_soup(self.PAGE_PREFIX + 'story/01.html')
            stories = soup.select('table[summary="List_Type01"] a[href]')
            for story in stories:
                story_url = self.PAGE_PREFIX + story['href'].replace('../', '')
                try:
                    episode = str(int(story.text.replace('#', ''))).zfill(2)
                except:
                    continue
                if self.is_image_exists(episode + '_1'):
                    continue
                if episode == '01':
                    ep_soup = soup
                else:
                    ep_soup = self.get_soup(story_url)
                if ep_soup is not None:
                    images = ep_soup.select('.ph img[src]')
                    self.image_list = []
                    for i in range(len(images)):
                        image_url = self.PAGE_PREFIX + images[i]['src'].split('?')[0]
                        image_url = self.remove_string(image_url, ['../', 'sn_'])
                        image_name = episode + '_' + str(i + 1)
                        self.add_to_image_list(image_name, image_url, to_jpg=True)
                    self.download_image_list(self.base_folder)
        except Exception as e:
            self.print_exception(e)

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX)

    def download_episode_preview_guess(self, print_url=False):
        self.download_guess_core_sys(self.PAGE_PREFIX, self.FINAL_EPISODE, self.IMAGES_PER_EPISODE, 19, 34, 40, 3,
                                     self.IMAGES_PER_EPISODE, print_url, check_content_length=True,
                                     more_than_amount=20000)


# Boukensha License wo Hakudatsu sareta Ossan dakedo, Manamusume ga Dekita node Nonbiri Jinsei wo Ouka suru
class BoukenshaLicenseDownload(Winter2027AnimeDownload, NewsTemplate):
    title = 'Boukensha License wo Hakudatsu sareta Ossan dakedo, Manamusume ga Dekita node Nonbiri Jinsei wo Ouka suru'
    keywords = [title, "I Lost My Adventurer's License, but It's Fine Because I Have an Adorable Daughter Now"]
    website = 'https://boukensha-license-anime.com/'
    twitter = 'BokenshaLicense'
    hashtags = ['冒険者ライセンス']
    folder_name = 'boukenshalicense'

    PAGE_PREFIX = website

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        pass

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX, article_select='.bl_news__item',
                                    title_select='.bl_news__ttl', date_select='.bl_news__year', id_select='a',
                                    next_page_select='.next.page-numbers', paging_type=3, paging_suffix='?page=%s')


# Doukyo Shiteiru Kensei no Onna Shishou ga Kawaisugite Mainichi Shiawase desu
class OnnashishoDownload(Winter2027AnimeDownload, NewsTemplate):
    title = 'Doukyo Shiteiru Kensei no Onna Shishou ga Kawaisugite Mainichi Shiawase desu'
    keywords = [title, 'My Sword Saint Master Is Too Cute to Live With!', 'Onna Shisho']
    website = 'https://onnashisho.deregula.com/'
    twitter = 'shisho_anime'
    hashtags = ['アニメ女師匠']
    folder_name = 'onnashisho'

    PAGE_PREFIX = website

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        try:
            soup = self.get_soup(self.PAGE_PREFIX)
            stories = soup.select('.p-top__story-panel')
            for story in stories:
                try:
                    episode = ''
                    ep_num = story.select('.p-top__story-ep')[0].text
                    for a in reversed(ep_num):
                        if a.isnumeric():
                            episode = a + episode
                    if len(episode) == 0:
                        continue
                    episode = str(int(episode)).zfill(2)
                    self.image_list = []
                    images = story.select('.p-top__story-thumb[data-full]')
                    for i in range(len(images)):
                        image_url = images[i]['data-full']
                        image_name = episode + '_' + str(i + 1)
                        self.add_to_image_list(image_name, image_url, to_jpg=True)
                    self.download_image_list(self.base_folder)
                except:
                    continue
        except Exception as e:
            self.print_exception(e)

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX, article_select='.c-news-row',
                                    title_select='.c-news-row__title', date_select='.c-news-row__date',
                                    id_select='a', paging_type=0, next_page_select='.page-numbers',
                                    next_page_eval_index_class='current', next_page_eval_index=-1)


# Gacha wo Mawashite Nakama wo Fuyasu
class GachanimeDownload(Winter2027AnimeDownload, NewsTemplate):
    title = 'Gacha wo Mawashite Nakama wo Fuyasu'
    keywords = [title, 'Gacha Girls Corps']
    website = 'https://gachanime.jp/'
    twitter = 'gachanime_pr'
    hashtags = ['gachanime']
    folder_name = 'gachanime'

    PAGE_PREFIX = website

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        pass

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX, article_select='.gn-news-item',
                                    title_select='.gn-news-item__title',date_select='.gn-news-item__date',
                                    id_select=None, id_has_id=False, next_page_select='.gn-nav-arrow--next',
                                    paging_type=0)


# Game Sekai Tensei Dankatsu
class DankatsuDownload(Winter2027AnimeDownload, NewsTemplate):
    title = 'Game Sekai Tensei Dankatsu'
    keywords = [title, 'Reincarnation in the Game World Dankatsu']
    website = 'https://dankatsu.com/'
    twitter = 'dankatsu_anime'
    hashtags = ['ダン活']
    folder_name = 'dankatsu'

    PAGE_PREFIX = website

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        pass

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX, article_select='article', title_select='h2',
                                    date_select='time', id_select='a', a_tag_prefix=self.PAGE_PREFIX + 'news/')


# Himekishi-sama no Himo
class HimehimoDownload(Winter2027AnimeDownload, NewsTemplate2):
    title = 'Himekishi-sama no Himo'
    keywords = [title, 'The Kept Man of the Princess Knight', 'himehimo']
    website = 'https://himehimo.jp/'
    twitter = 'himehimo0410'
    hashtags = ['姫騎士様のヒモ']
    folder_name = 'himehimo'

    PAGE_PREFIX = website

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        try:
            soup = self.get_soup(self.PAGE_PREFIX + 'story/01.html')
            stories = soup.select('table[summary="List_Type01"] a[href]')
            for story in stories:
                story_url = self.PAGE_PREFIX + story['href'].replace('../', '')
                try:
                    episode = str(int(story.text.replace('#', ''))).zfill(2)
                except:
                    continue
                if self.is_image_exists(episode + '_1'):
                    continue
                if episode == '01':
                    ep_soup = soup
                else:
                    ep_soup = self.get_soup(story_url)
                if ep_soup is not None:
                    images = ep_soup.select('.ph img[src]')
                    self.image_list = []
                    for i in range(len(images)):
                        image_url = self.PAGE_PREFIX + images[i]['src'].split('?')[0]
                        image_url = self.remove_string(image_url, ['../', 'sn_'])
                        image_name = episode + '_' + str(i + 1)
                        self.add_to_image_list(image_name, image_url, to_jpg=True)
                    self.download_image_list(self.base_folder)
        except Exception as e:
            self.print_exception(e)

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX)


# Isekai Munchkin
class MunchkinDownload(Winter2027AnimeDownload, NewsTemplate):
    title = 'Isekai Munchkin'
    keywords = [title, 'Otherworldly Munchkin']
    website = 'https://www.isekai-munchkin.com/'
    twitter = 'munchkin'
    hashtags = ['異世界マンチキン', 'munchkin']
    folder_name = 'munchkin'

    PAGE_PREFIX = website

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        pass

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX, article_select='.news-list a',
                                    date_select='.news-item__date', title_select='.news-item__title',
                                    id_select=None, a_tag_start_text_to_remove='../', a_tag_prefix=self.PAGE_PREFIX,
                                    next_page_select='.c-pagenavi__link--next', paging_type=3, paging_suffix='?page=%s')


# Isekai Tensei Soudouki
class SoudoukiDownload(Winter2027AnimeDownload, NewsTemplate2):
    title = 'Isekai Tensei Soudouki'
    keywords = [title, 'Multi-Mind Mayhem']
    website = 'https://www.soudouki.com/'
    twitter = 'soudouki_anime'
    hashtags = ['異世界転生騒動記']
    folder_name = 'soudouki'

    PAGE_PREFIX = website
    FINAL_EPISODE = 12
    IMAGES_PER_EPISODE = 6

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        try:
            soup = self.get_soup(self.PAGE_PREFIX + 'story/01.html', decode=True)
            stories = soup.select('.nwu_box a[href]')
            processed_urls = set()
            for story in stories:
                story_url = self.PAGE_PREFIX + story['href'].replace('../', '')
                if story_url in processed_urls:
                    continue
                processed_urls.add(story_url)
                try:
                    episode = str(int(story_url.split('/')[-1].split('.')[0])).zfill(2)
                except:
                    continue
                if self.is_image_exists(episode + '_1'):
                    continue
                if episode == '01':
                    ep_soup = soup
                else:
                    ep_soup = self.get_soup(story_url)
                if ep_soup is not None:
                    images = ep_soup.select('.ph img[src]')
                    self.image_list = []
                    for i in range(len(images)):
                        image_url = self.PAGE_PREFIX + images[i]['src'].split('?')[0]
                        image_url = self.remove_string(image_url, ['../', 'sn_'])
                        image_name = episode + '_' + str(i + 1)
                        self.add_to_image_list(image_name, image_url, to_jpg=True)
                    self.download_image_list(self.base_folder)
        except Exception as e:
            self.print_exception(e)

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX)

    def download_episode_preview_guess(self, print_url=False):
        self.download_guess_core_sys(self.PAGE_PREFIX, self.FINAL_EPISODE, self.IMAGES_PER_EPISODE, 21, 29, 32, 4,
                                     self.IMAGES_PER_EPISODE, print_url, check_content_length=True,
                                     more_than_amount=20000)


# Isshiki-san wa Koi wo Shiritai.
class IsshikisanDownload(Winter2027AnimeDownload, NewsTemplate2):
    title = 'Isshiki-san wa Koi wo Shiritai.'
    keywords = [title, 'Isshiki-san Wants to Know About Love', 'isshikisan']
    website = 'https://isshikisan-anime.com/'
    twitter = 'isshikisan_pr'
    hashtags = ['一式さん']
    folder_name = 'isshikisan'

    PAGE_PREFIX = website

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        pass

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX)


# Jirai nan desu ka? Chihara-san
class ChiharasanDownload(Winter2027AnimeDownload, NewsTemplate):
    title = 'Jirai nan desu ka? Chihara-san'
    keywords = [title, 'Are You a Landmine, Chihara-san?']
    website = 'https://chiharasan-anime.com/'
    twitter = 'chihara_anime'
    hashtags = ['アニメ地原さん']
    folder_name = 'chiharasan'

    PAGE_PREFIX = website
    FINAL_EPISODE = 12
    IMAGES_PER_EPISODE = 6

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        try:
            template = self.PAGE_PREFIX + 'assets/images/story/%s_%s.jpg'
            stop = False
            for i in range(self.FINAL_EPISODE):
                episode = str(i + 1).zfill(2)
                if self.is_image_exists(episode + '_' + str(self.IMAGES_PER_EPISODE)):
                    continue
                for j in range(self.IMAGES_PER_EPISODE):
                    image_url = template % (episode, str(j + 1).zfill(2))
                    image_name = episode + '_' + str(j + 1)
                    if self.download_image(image_url, self.base_folder + '/' + image_name) == -1:
                        stop = True
                        break
                if stop:
                    break
        except Exception as e:
            self.print_exception(e)

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX, article_select='article', title_select='h3',
                                    date_select='time', id_select=None, id_has_id=True,
                                    a_tag_prefix=self.PAGE_PREFIX + 'news/#')


# Kaketa Tsuki no Mercedes
class MercedesDownload(Winter2027AnimeDownload, NewsTemplate):
    title = 'Kaketa Tsuki no Mercedes'
    keywords = [title, 'Mercedes and the Waning Moon']
    website = 'https://mercedes-anime.com/'
    twitter = 'mercedes_anime'
    hashtags = ['欠けた月のメルセデス']
    folder_name = 'mercedes'

    PAGE_PREFIX = website

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        pass

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX, article_select='.c-card-news',
                                    date_select='time', title_select='h3', id_select='a',
                                    date_func=lambda x: x[0:4] + '.' + x[5:],
                                    next_page_select='.c-btn-pagination--next', paging_type=3, paging_suffix='?page=%s')


# Kekkaishi no Ichirinka
class IchirinkaDownload(Winter2027AnimeDownload):
    title = 'Kekkaishi no Ichirinka'
    keywords = [title, 'Bride of the Barrier Master']
    website = 'https://kekkaishi-ichirinka-anime.com/'
    twitter = 'ichirinka_anime'
    hashtags = ['結界師の一輪華']
    folder_name = 'ichirinka'

    PAGE_PREFIX = website

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        pass

    def download_news(self):
        try:
            results = []
            news_obj = self.get_last_news_log_object()
            news_prefix = self.PAGE_PREFIX + 'news/'
            json_obj = self.get_json(news_prefix + 'newslist.json')
            for item in json_obj:
                if 'date_y' in item and 'date_m' in item and 'date_d' in item\
                        and 'uniqueId' in item and 'title' in item:
                    try:
                        date = item['date_y'] + '.' + item['date_m'] + '.' + item['date_d']
                    except:
                        continue
                    title = item['title']
                    unique_id = item['uniqueId']
                    if len(unique_id) == 0 and 'directLinkUrl' in item and len(item['directLinkUrl']) > 1:
                        url = self.PAGE_PREFIX + item['directLinkUrl']
                    else:
                        url = news_prefix + item['uniqueId'] + '.html'
                    if news_obj is not None and (news_obj['id'] == url or news_obj['title'] == title
                                                 or date < news_obj['date']):
                        break
                    results.append(self.create_news_log_object(date, title, url))
            success_count = 0
            for result in reversed(results):
                process_result = self.create_news_log_from_news_log_object(result)
                if process_result == 0:
                    success_count += 1
            if len(results) > 0:
                self.create_news_log_cache(success_count, results[0])
        except Exception as e:
            self.print_exception(e, 'News')


# Kakunaru Ue wa
class KakunaruDownload(Winter2027AnimeDownload, NewsTemplate):
    title = 'Kakunaru Ue wa.'
    keywords = [title, 'Now That We Draw']
    website = 'https://kakunaru-anime.com/'
    twitter = 'kakunaru_anime'
    hashtags = ['描くなるアニメ']
    folder_name = 'kakunaru'

    PAGE_PREFIX = website

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        pass

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX, article_select='.newsList',
                                    date_select='.newsList__date', title_select='.newsList__title', id_select='a',
                                    date_func=lambda x: x[0:4] + '.' + x[5:])


# Kuroiwa Medaka ni Watashi no Kawaii ga Tsuujinai Season 2
class Medakawa2Download(Winter2027AnimeDownload, NewsTemplate):
    title = 'Kuroiwa Medaka ni Watashi no Kawaii ga Tsuujinai Season 2'
    keywords = [title, "Medaka Kuroiwa Is Impervious to My Charms", 'medakawa']
    website = 'https://monaxmedaka.com/'
    twitter = 'monaxmedaka'
    hashtags = ['メダかわ']
    folder_name = 'medakawa2'

    PAGE_PREFIX = website

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        try:
            story_url = self.PAGE_PREFIX + 'story/'
            soup = self.get_soup(story_url)
            if soup is None:
                return
            stories = soup.select('div.wp-pagenavi a.page,div.wp-pagenavi span[aria-current="page"]')
            for story in stories:
                try:
                    episode = str(int(story.select('.pageno')[0].text)).zfill(2)
                except:
                    continue
                if len(episode) == 0:
                    continue
                if story.name == 'a':
                    ep_soup = self.get_soup(story_url + story['href'])
                else:
                    ep_soup = soup
                if self.is_image_exists(episode + '_01'):
                    continue
                if ep_soup is None:
                    continue
                self.image_list = []
                images = ep_soup.select('.story__contentImg-swiper-slide img[src]')
                for i in range(len(images)):
                    image_name = episode + '_' + str(i + 1).zfill(2)
                    image_url = self.clear_resize_in_url(images[i]['src'])
                    self.add_to_image_list(image_name, image_url, to_jpg=True)
                self.download_image_list(self.base_folder)
        except Exception as e:
            self.print_exception(e)

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX, article_select='.newsList',
                                    title_select='.newsList__title', date_select='.newsList__date', id_select='a',
                                    paging_type=0, next_page_select='.wp-pagenavi>*',
                                    next_page_eval_index_class='current', next_page_eval_index=-1)


# Majutsu wo Kiwamete Tabi ni Deta Tensei Elf, Moteamashita Jumyou de Ikeru Densetsu to Naru
class TenseiElfDownload(Winter2027AnimeDownload):
    title = 'Majutsu wo Kiwamete Tabi ni Deta Tensei Elf, Moteamashita Jumyou de Ikeru Densetsu to Naru'
    keywords = [title, 'The Reincarnated Elf Left on a Journey to Master His Magic and With His Extra Lifespan Became a Living Legend', 'tenseielf']
    website = 'https://tenseielf.asmik-ace.co.jp/'
    twitter = 'tenseielf'
    hashtags = ['転生エルフ']
    folder_name = 'tenseielf'

    PAGE_PREFIX = website
    HEADERS = None
    FINAL_EPISODE = 12
    IMAGES_PER_EPISODE = 6

    def __init__(self):
        super().__init__()
        headers = HTTP_HEADER_USER_AGENT
        headers['Content-Type'] = 'application/json'
        self.HEADERS = headers

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        try:
            graphql_query = '{"query":"query Stories{stories(first:100,where:{orderby:{field:MENU_ORDER,order:ASC}})'\
                + '{nodes{menuOrder content}}}"}'
            json_obj = self.post_json(self.PAGE_PREFIX + 'cms/graphql', headers=self.HEADERS, data=graphql_query)
            for item in json_obj['data']['stories']['nodes']:
                episode = str(item['menuOrder']).zfill(2)
                images = BeautifulSoup(item['content'], 'html.parser').select('img[src]')
                for i in range(len(images)):
                    image_name = episode + '_' + str(i + 1)
                    image_url = self.clear_resize_in_url(images[i]['src'])
                    self.add_to_image_list(image_name, image_url, to_jpg=True)
                self.download_image_list(self.base_folder)
        except Exception as e:
            self.print_exception(e)

    def download_news(self):
        try:
            results = []
            news_obj = self.get_last_news_log_object()
            news_prefix = self.PAGE_PREFIX + 'news/'
            graphql_query = '{"query":"query Posts($first:Int!){posts(first:$first,where:{orderby:{field:DATE,'\
                + 'order:DESC}}){nodes{slug date title}}}","variables":{"first":100}}'
            json_obj = self.post_json(self.PAGE_PREFIX + 'cms/graphql', headers=self.HEADERS, data=graphql_query)
            for item in json_obj['data']['posts']['nodes']:
                date = item['date'][0:10].replace('-', '.')
                title = item['title']
                url = news_prefix + item['slug'] + '/'
                if news_obj is not None and (news_obj['id'] == url or news_obj['title'] == title
                                             or date < news_obj['date']):
                    break
                results.append(self.create_news_log_object(date, title, url))
            success_count = 0
            for result in reversed(results):
                process_result = self.create_news_log_from_news_log_object(result)
                if process_result == 0:
                    success_count += 1
            if len(results) > 0:
                self.create_news_log_cache(success_count, results[0])
        except Exception as e:
            self.print_exception(e, 'News')

    def download_episode_preview_guess(self, print_url=False, print_invalid=False):
        if self.is_image_exists(str(self.FINAL_EPISODE).zfill(2) + '_' + str(self.IMAGES_PER_EPISODE)):
            return

        folder = self.create_custom_directory('guess')
        template = self.PAGE_PREFIX + 'cms/wp-content/uploads/%s/%s/TEF_%s_%s.jpg'
        current_date = datetime.now() + timedelta(hours=1)
        year = current_date.strftime('%Y')
        month = current_date.strftime('%m')
        is_successful = False
        for i in range(1, self.FINAL_EPISODE + 1):
            episode = str(i).zfill(2)
            if self.is_image_exists(episode + '_1') or self.is_image_exists(episode + '_1', folder):
                continue
            is_success = False
            for j in range(self.IMAGES_PER_EPISODE):
                image_name = episode + '_' + str(j + 1)
                image_url = (template % (year, month, episode, str(j + 1).zfill(2)))
                if print_url:
                    print(image_url)
                if self.is_valid_url(image_url, is_image=True):
                    print('VALID - ' + image_url)
                    self.download_image(image_url, folder + '/' + image_name, to_jpg=True)
                    is_successful = True
                    is_success = True
                elif print_invalid:
                    print('INVALID - ' + image_url)
                if not is_success:
                    break
            if not is_success:
                break
        if is_successful:
            print(self.__class__.__name__ + ' - Guessed correctly!')
        return is_successful


# Sudachi no Maoujou
class SudachiDownload(Winter2027AnimeDownload, NewsTemplate):
    title = 'Sudachi no Maoujou'
    keywords = [title, "The Fledgling Demon Lord's Starter Shop"]
    website = 'https://www.sudachi-anime.com/'
    twitter = 'sudachi_anime'
    hashtags = ['すだちアニメ']
    folder_name = 'sudachi'

    PAGE_PREFIX = website

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        try:
            soup = self.get_soup(self.PAGE_PREFIX + 'story/')
            articles = soup.select('.p-story-episode[data-story-panel]')
            for article in articles:
                try:
                    episode = str(int(article['data-story-panel'])).zfill(2)
                except:
                    continue
                self.image_list = []
                images = article.select('.p-story-episode__thumbs img[src]')
                for i in range(len(images)):
                    image_url = self.clear_resize_in_url(images[i]['src'])
                    image_name = episode + '_' + str(i + 1)
                    self.add_to_image_list(image_name, image_url)
                self.download_image_list(self.base_folder)
        except Exception as e:
            self.print_exception(e)

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX, article_select='.c-news-item',
                                    title_select='.c-news-item__title', date_select='.c-news-item__date', id_select='a',
                                    next_page_select='.c-page-nav__right a[href]', paging_type=0)


# Yuukyuu no Gusha Asley no, Kenja no Susume
class AsleyDownload(Winter2027AnimeDownload, NewsTemplate):
    title = 'Yuukyuu no Gusha Asley no, Kenja no Susume'
    keywords = [title, "The Eternal Fool's Words of Wisdom"]
    website = 'https://asley-anime.com/'
    twitter = 'asley_anime'
    hashtags = ['アニメアズリー ']
    folder_name = 'asley'

    PAGE_PREFIX = website

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        try:
            soup = self.get_soup(self.PAGE_PREFIX + 'story/')
            stories = soup.select('.story-panel--episode')
            for story in stories:
                try:
                    episode = ''
                    ep_num = story.select('.story-entry__number')[0].text
                    for a in reversed(ep_num):
                        if a.isnumeric():
                            episode = a + episode
                    if len(episode) == 0:
                        continue
                    episode = str(int(episode)).zfill(2)
                except:
                    continue
                self.image_list = []
                images = story.select('button.story-gallery__thumb[data-story-image]')
                for i in range(len(images)):
                    image_url = images[i]['data-story-image']
                    image_name = episode + '_' + str(i + 1)
                    self.add_to_image_list(image_name, image_url, to_jpg=True)
                self.download_image_list(self.base_folder)
        except Exception as e:
            self.print_exception(e)

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX, article_select='.news__card',
                                    title_select='.news__card-title', date_select='.news__date', id_select=None,
                                    next_page_select='.next.page-numbers', paging_type=0,
                                    next_page_eval_index=-1, next_page_eval_index_class='is-disabled')


# Zatsuyou Fuyo Jutsushi ga Jibun no Saikyou ni Kizuku made
class ZatsuyofuyoDownload(Winter2027AnimeDownload, NewsTemplate):
    title = 'Zatsuyou Fuyo Jutsushi ga Jibun no Saikyou ni Kizuku made'
    keywords = [title, 'Magical Buffs: The Support Caster Is Stronger Than He Realized!', 'zatsuyofuyo']
    website = 'https://zatsuyofuyo-pr.com/'
    twitter = 'zatsuyofuyo_pr'
    hashtags = ['雑用付与術師']
    folder_name = 'zatsuyofuyo'

    PAGE_PREFIX = website
    FINAL_EPISODE = 12
    IMAGES_PER_EPISODE = 6

    def __init__(self):
        super().__init__()

    def run(self):
        self.download_episode_preview()
        self.download_news()

    def download_episode_preview(self):
        try:
            soup = self.get_soup(self.PAGE_PREFIX)
            stories = soup.select('.story-box')
            for story in stories:
                try:
                    episode = ''
                    ep_num = story.select('.num')[0].text
                    for a in reversed(ep_num):
                        if a.isnumeric():
                            episode = a + episode
                    if len(episode) == 0:
                        continue
                    episode = str(int(episode)).zfill(2)
                except:
                    continue
                self.image_list = []
                images = story.select('.ss.swiper-slide img[src]')
                for i in range(len(images)):
                    image_url = images[i]['src']
                    image_name = episode + '_' + str(i + 1)
                    self.add_to_image_list(image_name, image_url, to_jpg=True)
                self.download_image_list(self.base_folder)
        except Exception as e:
            self.print_exception(e)

    def download_news(self):
        self.download_template_news(page_prefix=self.PAGE_PREFIX, article_select='.news-item', title_select='.title',
                                    date_select='.date', id_select='a', next_page_select='.next.page-numbers',
                                    paging_type=0)

    def download_episode_preview_guess(self, print_invalid=False, download_valid=True):
        if self.is_image_exists(str(self.FINAL_EPISODE).zfill(2) + '_' + str(self.IMAGES_PER_EPISODE)):
            return

        folder = self.create_custom_directory('guess')
        template = self.PAGE_PREFIX + 'wp/wp-content/uploads/%s/%s/%s.jpg'
        current_date = datetime.now() + timedelta(hours=1)
        year = current_date.strftime('%Y')
        month = current_date.strftime('%m')
        is_successful = False
        valid_urls = []
        for j in range(self.IMAGES_PER_EPISODE):
            k = 0
            while k < 20:
                if k == 0:
                    append = ''
                else:
                    append = '-' + str(k)
                image_folder = folder + '/' + year + '/' + month
                image_name = str(j + 1).zfill(2) + append
                if not self.is_image_exists(image_name, image_folder):
                    image_url = template % (year, month, image_name)
                    if self.is_valid_url(image_url, is_image=True):
                        print('VALID - ' + image_url)
                        is_successful = True
                        valid_urls.append({'name': image_name, 'url': image_url, 'folder': image_folder})
                    else:
                        if print_invalid:
                            print('INVALID - ' + image_url)
                        break
                k += 1
        if download_valid and len(valid_urls) > 0:
            for valid_url in valid_urls:
                image_name = valid_url['name']
                image_folder = valid_url['folder']
                if not os.path.exists(image_folder):
                    os.makedirs(image_folder)
                self.download_image(valid_url['url'], image_folder + '/' + image_name, to_jpg=True)
        if is_successful:
            print(self.__class__.__name__ + ' - Guessed correctly!')
        return is_successful
