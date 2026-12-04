# View
/// html | section
## ساخت ویو 
:::nexelcode{ title="home.py"}
from nexelpy import Route,View
@Route("/")
async def home():
    x = View(__file__)
    #code...
    return x.RESPONSE()
:::nexelcodeend

+ از View یک اینستنس بسازید .
+ متد ریسپانس رو ریترن کنید .
+ دنیایی از ابزار های ساخت وب از طریق آبجکت x در دستان شماست .
///

/// html | section
## المنت ها
همه ی تگ های رسمی html از طریق نامشون در دسترس هستند.
:::nexelcode{ title="home.py"}
x.h1("this is title")
x.p("this is paragraph")
x.button("click me!")
:::nexelcodeend

## ورودی های المنت ها
###### ورودی های همه ی تگ ها یکسان هستند
:::nexelcode{ title="Elements"}
x.p(text,parent,props,**attributes)
:::nexelcodeend
| Item              | type | descript |
| ------------------| ---- |--------- |
|text|str| مقدار اینر تکست تگ |
|parent|View object|یک آبجکت ساخته شده از یک المنت را به عنوان پرنت میپذیرد|
|props|str| اتریبیوت های بدون ولیو در اچ تی ام ال مثل cheked active |
|attributes|keyword args|هر اتریبیوت رسمی و غیر رسمی که در اچ تی ام ال وجود دارد را میتونید به صورا کلید ولیو به المنت اضافه کنید

+ پرنت در صورت None بودن به بادی اپند میشه
+ کلاس یه کلمه رزو شده پاتون است برای نوشتن کلاس از Class با سی بزرگ استفاده کنید.
+ برای نوشتن دش در کلید از __ دوتا آندر لاین استفاده کنید این در تمام نکل پای وجود داه نه فقط در ویو data__number=24 ,data__name="nexelpy"
+ پراپز به صورت استرینگ ورودی را میگیرد میتونید چند پراپ همزمان با گذاشتن فاصله به تگ اضافه کنید
///



:::nexelcode{ title="example"}
x.h1("this is title",id="title",Class="bg-red text-dark",style="width:300px;height:100px",data__number=24)
:::nexelcodeend

