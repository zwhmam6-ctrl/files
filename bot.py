import discord
from discord.ext import commands, tasks
from datetime import datetime
import random
import os
from dotenv import load_dotenv

# تحميل متغيرات البيئة
load_dotenv()

# إعدادات البوت
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# الألوان
COLOR_SUCCESS = discord.Color.green()
COLOR_ERROR = discord.Color.red()
COLOR_INFO = discord.Color.blue()

# الحصول على التوكن من متغيرات البيئة
TOKEN = os.getenv('DISCORD_TOKEN')
if not TOKEN:
    print("❌ خطأ: لم يتم العثور على DISCORD_TOKEN")
    print("تأكد من إضافة DISCORD_TOKEN في Render Environment Variables")
    exit()

@bot.event
async def on_ready():
    print(f"✅ البوت متصل باسم: {bot.user}")
    print(f"📊 عدد السيرفرات: {len(bot.guilds)}")
    try:
        synced = await bot.tree.sync()
        print(f"🔄 تم مزامنة {len(synced)} أمر")
    except Exception as e:
        print(f"❌ خطأ في المزامنة: {e}")
    
    daily_message.start()
    status_task.start()

# ========================= تحديث الحالة =========================

@tasks.loop(seconds=30)
async def status_task():
    """تحديث حالة البوت"""
    statuses = [
        "🤖 /مساعدة للأوامر",
        f"👥 {len(bot.guilds)} سيرفرات",
        "✨ Discord Bot 2024"
    ]
    await bot.change_presence(activity=discord.Game(random.choice(statuses)))

# ========================= أوامر الترحيب =========================

@bot.event
async def on_member_join(member):
    """رسالة ترحيب عند دخول عضو جديد"""
    try:
        embed = discord.Embed(
            title=f"🎉 مرحباً {member.name}!",
            description=f"أهلاً بك في السيرفر **{member.guild.name}**",
            color=COLOR_SUCCESS
        )
        embed.set_thumbnail(url=member.avatar.url if member.avatar else "")
        embed.add_field(name="عدد الأعضاء", value=str(member.guild.member_count), inline=False)
        embed.timestamp = datetime.now()
        
        channel = member.guild.text_channels[0]
        if channel and channel.permissions_for(member.guild.me).send_messages:
            await channel.send(embed=embed)
    except Exception as e:
        print(f"خطأ في الترحيب: {e}")

# ========================= أوامر معلومات =========================

@bot.tree.command(name="server", description="معلومات السيرفر")
async def server(interaction: discord.Interaction):
    """عرض معلومات السيرفر"""
    try:
        guild = interaction.guild
        embed = discord.Embed(
            title=f"📋 معلومات {guild.name}",
            color=COLOR_INFO
        )
        embed.set_thumbnail(url=guild.icon.url if guild.icon else "")
        embed.add_field(name="🆔 معرف السيرفر", value=guild.id, inline=False)
        embed.add_field(name="👥 عدد الأعضاء", value=guild.member_count, inline=False)
        embed.add_field(name="📅 تاريخ الإنشاء", value=guild.created_at.strftime("%d/%m/%Y"), inline=False)
        embed.add_field(name="🔐 مستوى التحقق", value=guild.verification_level.name, inline=False)
        embed.add_field(name="💬 عدد القنوات", value=len(guild.channels), inline=False)
        embed.timestamp = datetime.now()
        
        await interaction.response.send_message(embed=embed)
    except Exception as e:
        await interaction.response.send_message(f"❌ حدث خطأ: {e}", ephemeral=True)

@bot.tree.command(name="user", description="معلومات المستخدم")
async def user(interaction: discord.Interaction, member: discord.Member = None):
    """عرض معلومات المستخدم"""
    try:
        member = member or interaction.user
        embed = discord.Embed(
            title=f"👤 معلومات {member.name}",
            color=COLOR_INFO
        )
        embed.set_thumbnail(url=member.avatar.url if member.avatar else "")
        embed.add_field(name="🆔 معرف المستخدم", value=member.id, inline=False)
        embed.add_field(name="📅 تاريخ الإنشاء", value=member.created_at.strftime("%d/%m/%Y"), inline=False)
        embed.add_field(name="➡️ انضم للسيرفر", value=member.joined_at.strftime("%d/%m/%Y") if member.joined_at else "غير متوفر", inline=False)
        embed.add_field(name="📍 الحالة", value=member.status.name, inline=False)
        embed.add_field(name="🎮 النشاط", value=member.activity.name if member.activity else "لا يوجد", inline=False)
        embed.timestamp = datetime.now()
        
        await interaction.response.send_message(embed=embed)
    except Exception as e:
        await interaction.response.send_message(f"❌ حدث خطأ: {e}", ephemeral=True)

# ========================= أوامر التسلية =========================

@bot.tree.command(name="رمية", description="رمي حجر نرد")
async def roll(interaction: discord.Interaction):
    """رمي حجر نرد"""
    try:
        result = random.randint(1, 6)
        embed = discord.Embed(
            title="🎲 رمية النرد",
            description=f"لقد حصلت على: **{result}** 🎯",
            color=COLOR_SUCCESS
        )
        embed.timestamp = datetime.now()
        await interaction.response.send_message(embed=embed)
    except Exception as e:
        await interaction.response.send_message(f"❌ حدث خطأ: {e}", ephemeral=True)

@bot.tree.command(name="عملة", description="رمي عملة")
async def coin(interaction: discord.Interaction):
    """رمي عملة معدنية"""
    try:
        result = random.choice(["صورة 🪙", "كتابة 📄"])
        embed = discord.Embed(
            title="🪙 رمية العملة",
            description=f"النتيجة: **{result}**",
            color=COLOR_SUCCESS
        )
        embed.timestamp = datetime.now()
        await interaction.response.send_message(embed=embed)
    except Exception as e:
        await interaction.response.send_message(f"❌ حدث خطأ: {e}", ephemeral=True)

@bot.tree.command(name="اختر", description="اختيار عشوائي من خيارات")
async def choose(interaction: discord.Interaction, choice1: str, choice2: str, choice3: str = None):
    """اختيار عشوائي من الخيارات"""
    try:
        choices = [choice1, choice2]
        if choice3:
            choices.append(choice3)
        
        result = random.choice(choices)
        embed = discord.Embed(
            title="🎯 الاختيار العشوائي",
            description=f"تم الاختيار: **{result}**",
            color=COLOR_SUCCESS
        )
        embed.timestamp = datetime.now()
        await interaction.response.send_message(embed=embed)
    except Exception as e:
        await interaction.response.send_message(f"❌ حدث خطأ: {e}", ephemeral=True)

# ========================= أوامر الإدارة =========================

@bot.tree.command(name="حذف", description="حذف عدد من الرسائل")
@discord.app_commands.checks.has_permissions(manage_messages=True)
async def purge(interaction: discord.Interaction, amount: int = 10):
    """حذف رسائل من القناة"""
    try:
        if amount > 100:
            await interaction.response.send_message("❌ لا يمكن حذف أكثر من 100 رسالة", ephemeral=True)
            return
        
        deleted = await interaction.channel.purge(limit=amount)
        embed = discord.Embed(
            title="🗑️ تم حذف الرسائل",
            description=f"تم حذف **{len(deleted)}** رسالة",
            color=COLOR_SUCCESS
        )
        embed.timestamp = datetime.now()
        await interaction.response.send_message(embed=embed, ephemeral=True)
    except Exception as e:
        await interaction.response.send_message(f"❌ حدث خطأ: {e}", ephemeral=True)

@bot.tree.command(name="ميوت", description="إسكات عضو")
@discord.app_commands.checks.has_permissions(moderate_members=True)
async def mute(interaction: discord.Interaction, member: discord.Member, duration: int = 5):
    """إسكات عضو لمدة معينة (بالدقائق)"""
    try:
        import datetime as dt
        
        mute_duration = dt.timedelta(minutes=duration)
        await member.timeout(mute_duration, reason=f"Muted by {interaction.user}")
        
        embed = discord.Embed(
            title="🔇 تم إسكات العضو",
            description=f"تم إسكات {member.mention} لمدة {duration} دقيقة",
            color=COLOR_SUCCESS
        )
        embed.timestamp = datetime.now()
        await interaction.response.send_message(embed=embed)
    except Exception as e:
        await interaction.response.send_message(f"❌ حدث خطأ: {e}", ephemeral=True)

@bot.tree.command(name="حظر", description="حظر عضو")
@discord.app_commands.checks.has_permissions(ban_members=True)
async def ban(interaction: discord.Interaction, member: discord.Member, reason: str = "بدون سبب"):
    """حظر عضو من السيرفر"""
    try:
        await member.ban(reason=reason)
        
        embed = discord.Embed(
            title="🚫 تم حظر العضو",
            description=f"تم حظر {member.mention}\n**السبب:** {reason}",
            color=COLOR_ERROR
        )
        embed.timestamp = datetime.now()
        await interaction.response.send_message(embed=embed)
    except Exception as e:
        await interaction.response.send_message(f"❌ حدث خطأ: {e}", ephemeral=True)

# ========================= رسائل تلقائية =========================

@tasks.loop(hours=24)
async def daily_message():
    """رسالة يومية تحفيزية"""
    try:
        quotes = [
            "💪 كل يوم جديد هو فرصة جديدة!",
            "🌟 أنت أقوى مما تعتقد!",
            "🎯 حقق أحلامك خطوة بخطوة!",
            "🔥 لا تستسلم أبداً!",
            "🚀 النجاح يبدأ بخطوة واحدة!"
        ]
        
        for guild in bot.guilds:
            try:
                channel = guild.text_channels[0]
                if channel and channel.permissions_for(guild.me).send_messages:
                    quote = random.choice(quotes)
                    embed = discord.Embed(
                        title="💭 حكمة اليوم",
                        description=quote,
                        color=COLOR_SUCCESS
                    )
                    embed.timestamp = datetime.now()
                    await channel.send(embed=embed)
            except:
                pass
    except Exception as e:
        print(f"خطأ في الرسالة اليومية: {e}")

# ========================= أوامر مساعدة =========================

@bot.tree.command(name="مساعدة", description="عرض جميع الأوامر")
async def help(interaction: discord.Interaction):
    """عرض قائمة الأوامر"""
    try:
        embed = discord.Embed(
            title="📖 قائمة الأوامر",
            description="اليك جميع الأوامر المتاحة:",
            color=COLOR_INFO
        )
        
        commands_list = {
            "📋 **أوامر المعلومات**": [
                "/server - معلومات السيرفر",
                "/user - معلومات المستخدم"
            ],
            "🎮 **أوامر التسلية**": [
                "/رمية - رمي حجر نرد",
                "/عملة - رمي عملة",
                "/اختر - اختيار عشوائي"
            ],
            "🛡️ **أوامر الإدارة**": [
                "/حذف - حذف رسائل",
                "/ميوت - إسكات عضو",
                "/حظر - حظر عضو"
            ]
        }
        
        for category, cmds in commands_list.items():
            embed.add_field(name=category, value="\n".join(cmds), inline=False)
        
        embed.set_footer(text="استخدم / للبدء")
        embed.timestamp = datetime.now()
        await interaction.response.send_message(embed=embed)
    except Exception as e:
        await interaction.response.send_message(f"❌ حدث خطأ: {e}", ephemeral=True)

# ========================= معالج الأخطاء =========================

@bot.event
async def on_command_error(ctx, error):
    """معالج أخطاء الأوامر"""
    embed = discord.Embed(
        title="❌ حدث خطأ",
        description=str(error),
        color=COLOR_ERROR
    )
    embed.timestamp = datetime.now()
    await ctx.send(embed=embed)

@bot.tree.error
async def on_app_command_error(interaction: discord.Interaction, error: discord.app_commands.AppCommandError):
    """معالج أخطاء الأوامر المائلة"""
    await interaction.response.send_message(
        f"❌ حدث خطأ: {error}",
        ephemeral=True
    )

# ========================= تشغيل البوت =========================

print("🚀 جاري تشغيل البوت على Render...")
print(f"🤖 البوت: {bot.user if bot.user else 'جاري الاتصال...'}")

try:
    bot.run(TOKEN)
except Exception as e:
    print(f"❌ خطأ في تشغيل البوت: {e}")
    exit()
