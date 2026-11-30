"""Builds every page of the site from one shared header/footer.
Edit content below, then run:  python build.py
Outputs: index.html, about-us.html, services.html, 9 service pages, gallery.html,
blog.html, blogs/*.html, contact-us.html, site-map.html (same URLs as the old site)."""
import os
from html import escape as e

IMG = 'https://www.newbalajicraneservice.com/images/'  # images stay on the live server
PHONE, PHONE_TEL, WA = '+91-9871181494', '+919871181494', 'https://wa.me/919871181494'
EMAIL = 'newbalajicraneservices@gmail.com'
ADDRESS = 'A-1/8, Street No 01, Mandoli Extension, New Delhi, Delhi, India - 110093'
MAP = ('https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d28018.097559923306!2d77.31033200000002!3d28.699062'
       '!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x390cfbcd80f80be7%3A0x72e9ce1b9e6e3bba'
       '!2sNew%20Balaji%20Crane%20Service-%20Best%20Crane%20Service%20provider%20in%20Delhi%20NCR%2CGhaziabad%2CGurugram%20%2CNoida%2C%20Faridabad'
       '!5e0!3m2!1sen!2sin!4v1739361271317!5m2!1sen!2sin')
LOGO = IMG + 'header_files/56915-removebg-preview.png'
HERO_BG = 'https://www.newbalajicraneservice.com/img/slider3.png'

def icon(paths, size=20, fill=False):
    a = 'fill="currentColor"' if fill else 'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" {a} aria-hidden="true">{paths}</svg>'
I_PIN = '<path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>'
I_PHONE = '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>'
I_MAIL = '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>'
I_CLOCK = '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>'
I_WA = '<path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5 2.5 1 3 .8 3.6.7.6-.1 1.8-.7 2-1.5.3-.7.3-1.3.2-1.5-.1-.1-.3-.2-.6-.3zM12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2z"/>'

# ---------------- content (copied from the current site) ----------------
SERVICES = [  # slug, name, image, page <title>, meta description, paragraphs
 ('crawler-crane-services-50-150-ton', 'Crawler Crane Services 50-150 Ton', 'crawler-crane-services-50-150-ton.png',
  'Crawler Crane Services 50-150 Ton', 'Crawler Crane Services 50-150 Ton', [
  'At New Balaji Crane Services, we specialize in reliable and heavy-duty Crawler Crane Services 50-150 Ton for industrial, construction, infrastructure, and lifting projects. With advanced machinery and experienced operators, we ensure safe handling, smooth operations, and efficient project execution for every client requirement. Our commitment to quality service and timely support makes us a trusted name in the crane service industry.',
  'New Balaji Crane Services offers professional Crawler Crane Services 50-150 Ton designed to handle challenging lifting tasks with precision and stability. Our crawler cranes are suitable for heavy material lifting, plant installation, bridge work, and large-scale construction activities. We focus on safety standards, modern equipment, and dependable performance to deliver excellent results across different project sites.',
  'With years of industry experience, New Balaji Crane Services has earned a strong reputation for providing efficient Crawler Crane Services 50-150 Ton at competitive pricing. Our skilled team understands project requirements and delivers customized lifting solutions that help clients complete work smoothly and on schedule. We aim to provide dependable crane support with maximum customer satisfaction and operational excellence.']),
 ('truck-mounted-crane-rental', 'Truck Mounted Crane Rental', 'truck-mounted-crane-rental.jpg',
  'Truck Mounted Crane Rental Services in Mandoli Extension, New Delhi',
  'New Balaji Crane Service - Truck mounted crane rental services in mandoli extension, new delhi, india. Truck mounted crane rental charges. Contact us for more.', [
  'New Balaji Crane Service offers top-of-the-line truck-mounted crane services, providing exceptional lifting solutions for various projects. Our fleet features advanced truck-mounted cranes, designed for versatility, reliability, and efficiency. These cranes are perfect for construction, industrial, and maintenance tasks, ensuring optimal performance in diverse environments.',
  'Our experienced operators are highly trained and certified, prioritizing safety and precision in every job. They are adept at handling complex lifting operations, ensuring that your project is completed on time and within budget. With a focus on customer satisfaction, New Balaji Crane Service delivers personalized service, tailoring solutions to meet your specific needs.',
  'The truck-mounted cranes are equipped with cutting-edge technology, enabling precise control and maneuverability. This ensures minimal disruption to your site and maximizes productivity. Whether you need to lift heavy machinery, move construction materials, or perform maintenance tasks at height, our cranes are up to the challenge.',
  'Choose New Balaji Crane Service for reliable, efficient, and safe truck-mounted crane solutions. We are committed to excellence, providing top-tier equipment and expert operators to meet all your lifting needs. Contact us today to learn more about our services and how we can assist with your next project.']),
 ('all-terrain-crane-rental', 'All Terrain Crane Rental', 'all-terrain-crane-rental.png',
  'All Terrain Crane Rental Services in Mandoli Extension, New Delhi',
  'New Balaji Crane Service - All Terrain crane rental services in mandoli extension, new delhi, india. All Terrain crane rental charges. Call now & get all details.', [
  'New Balaji Crane Service offers premier all-terrain crane solutions, ideal for a variety of challenging lifting tasks. Our fleet features state-of-the-art all-terrain cranes, known for their versatility, strength, and adaptability. These cranes excel in both urban and rugged environments, making them perfect for construction, infrastructure projects, and industrial applications.',
  "Our skilled operators are highly trained and certified, ensuring every job is executed with precision and safety. They bring extensive experience in handling complex lifting operations, guaranteeing your project's timely and cost-effective completion. At New Balaji Crane Service, customer satisfaction is our top priority, and we tailor our services to meet your unique requirements.",
  'The all-terrain cranes are equipped with the latest technology, offering superior control and maneuverability. This allows for efficient operation even in tight spaces or challenging terrains, minimizing disruption and maximizing productivity. Whether you need to lift heavy equipment, transport construction materials, or perform high-altitude maintenance, our cranes are up to the task.',
  'Choose New Balaji Crane Service for reliable, efficient, and safe all-terrain crane solutions. We are committed to providing top-quality equipment and expert operators to meet all your lifting needs. Contact us today to discover how we can support your next project.']),
 ('rough-terrain-crane-rental', 'Rough Terrain Crane Rental', 'rough-terrain-cranes.jpg',
  'Best Rough Terrain Crane Rental Services in New Delhi',
  'New Balaji Crane Service - Best rough terrain crane rental services in mandoli extension, new delhi, india. Rough terrain crane rental charges. Very famous agency.', [
  'New Balaji Crane Service provides exceptional rough terrain crane solutions, perfect for handling tough lifting tasks in challenging environments. Our fleet features advanced rough terrain cranes, designed for durability, strength, and superior performance on uneven and rugged surfaces. These cranes are ideal for construction sites, industrial projects, and infrastructure development.',
  'Our certified operators are highly skilled and experienced, ensuring precision and safety in every lift. They are adept at navigating complex lifting operations, ensuring that your project is completed efficiently and within budget. At New Balaji Crane Service, we prioritize customer satisfaction, offering tailored solutions to meet your specific needs.',
  'Equipped with cutting-edge technology, our rough terrain cranes offer excellent maneuverability and control, even in the most demanding conditions. This ensures minimal disruption and maximum productivity on your site. Whether you need to lift heavy machinery, move large materials, or perform maintenance tasks in hard-to-reach areas, our cranes are up to the challenge.',
  'Choose New Balaji Crane Service for reliable, efficient, and safe rough terrain crane solutions. We are dedicated to providing top-tier equipment and expert operators to meet all your lifting requirements. Contact us today to learn more about our services and how we can assist with your next project.']),
 ('pick-and-carry-crane-rental', 'Pick And Carry Crane Rental', 'pick-and-carry-crane-rental.png',
  'Best Pick And Carry Crane Rental Services in New Delhi',
  'New Balaji Crane Service - Pick and carry crane rental services in mandoli extension, new delhi, india. Best pick and carry crane rental at reasonable charge.', [
  'New Balaji Crane Service offers versatile pick & carry crane solutions designed to handle a wide range of lifting and transporting tasks with ease. Our fleet includes advanced pick & carry cranes known for their agility, maneuverability, and efficiency in various environments. These cranes are perfect for indoor and outdoor applications, including construction sites, industrial facilities, and event setups.',
  'Our operators are highly trained and certified, ensuring safe and precise operation for every job. They bring extensive experience in navigating tight spaces and handling delicate loads, ensuring your project is completed smoothly and on schedule. At New Balaji Crane Service, customer satisfaction is paramount, and we customize our services to meet your specific needs.',
  'Equipped with modern technology, our pick & carry cranes offer excellent control and stability, making them suitable for lifting, moving, and placing loads with precision. Whether you need to relocate heavy machinery, position materials in confined spaces, or support event installations, our cranes provide efficient solutions.',
  'Choose New Balaji Crane Service for reliable, efficient, and safe pick & carry crane services. We are committed to delivering top-quality equipment and skilled operators to meet all your lifting requirements. Contact us today to discuss how we can support your next project or event.']),
 ('boom-lift-crane-rental', 'Boom Lift Crane Rental', 'boom-lift-cranes.png',
  'Boom Lift Crane Rental Services in Mandoli Extension, New Delhi',
  'New Balaji Crane Service - Boom lift crane rental services in mandoli extension, new delhi, india. Boom lift crane rental services at reasonable charge. Call now.', [
  'New Balaji Crane Service offers reliable boom lift crane solutions designed to provide elevated access and precise maneuverability for a variety of applications. Our fleet includes advanced boom lift cranes known for their robustness, versatility, and safety features. These cranes are ideal for construction projects, maintenance tasks, and industrial applications where vertical access is essential.',
  'Our operators are highly trained and certified, ensuring safe and efficient operation of the boom lift cranes. They have extensive experience in navigating challenging environments and ensuring compliance with safety regulations, ensuring your project proceeds smoothly and on time. At New Balaji Crane Service, we prioritize customer satisfaction and tailor our services to meet your specific needs.',
  'Equipped with state-of-the-art technology, our boom lift cranes offer excellent reach and precision control, enabling operators to work at height with confidence and accuracy. Whether you need to perform maintenance at elevated levels, access hard-to-reach areas, or facilitate construction activities, our cranes provide dependable solutions.',
  'Choose New Balaji Crane Service for top-quality, efficient, and safe boom lift crane services. We are dedicated to delivering superior equipment and skilled operators to meet all your lifting requirements. Contact us today to discuss how we can support your next project or maintenance task.']),
 ('truck-mounted-boom-lift-crane-rental', 'Truck Mounted Boom Lift Crane Rental', 'truck-mounted-boom-lift-crane-rental.png',
  'Truck Mounted Boom Lift Crane Rental Services in New Delhi',
  'Truck mounted boom lift crane rental services in mandoli extension, new delhi, india. Contact New Balaji Crane Service and get complete details. Crane rental.', [
  'New Balaji Crane Service offers cutting-edge truck-mounted boom lift crane solutions designed to provide versatile and efficient access to elevated work areas. Our fleet features state-of-the-art truck-mounted boom lift cranes known for their mobility, reach, and stability. These cranes are ideal for a wide range of applications, including construction projects, building maintenance, and industrial tasks where flexible and precise vertical access is crucial.',
  'Our operators are highly trained and certified, ensuring safe and expert operation of the truck-mounted boom lift cranes. They possess extensive experience in handling complex lifting scenarios and adhere strictly to safety protocols, ensuring smooth execution of your project with minimal downtime. At New Balaji Crane Service, customer satisfaction is paramount, and we customize our services to meet your specific project requirements.',
  'Equipped with advanced technology, our truck-mounted boom lift cranes offer superior maneuverability and control, enabling efficient positioning and operation in diverse environments. Whether you need to access rooftops, perform facade maintenance, or conduct aerial construction work, our cranes provide reliable and effective solutions.',
  'Choose New Balaji Crane Service for dependable, efficient, and safe truck-mounted boom lift crane services. Contact us today to discuss how we can support your next project or maintenance operation.']),
 ('hydraulic-telescopic-crane-rental', 'Hydraulic Telescopic Crane Rental', 'hydraulic-telescopic-cranes.jpg',
  'Best Hydraulic Telescopic Crane Rental Services in New Delhi',
  'New Balaji Crane Service is providing best hydraulic telescopic crane rental services in mandoli extension, new delhi, india. Crane rental at low charge.', [
  'New Balaji Crane Service specializes in providing high-performance Hydraulic Telescopic Cranes solutions tailored to meet diverse lifting needs. Our fleet features advanced hydraulic telescopic cranes renowned for their versatility, strength, and precision in various industries, including construction, infrastructure development, and event management.',
  'Our certified operators are highly skilled and trained to handle complex lifting operations with utmost safety and efficiency. They bring extensive experience in maneuvering telescopic cranes to ensure optimal performance and timely project completion. At New Balaji Crane Service, we prioritize customer satisfaction, offering customized solutions to meet specific project requirements and deadlines.',
  'Equipped with cutting-edge technology, our hydraulic telescopic cranes deliver exceptional reach and lifting capacity, making them ideal for tasks that require precise positioning and heavy lifting at height. Whether you need to lift materials, install equipment, or support construction activities, our cranes provide reliable and effective solutions.',
  'Choose New Balaji Crane Service for reliable, efficient, and safe hydraulic telescopic cranes services. We are committed to delivering top-quality equipment and expert operators to support your lifting operations. Contact us today to discuss how we can assist with your next project or event.']),
 ('hydra-crane-rental', 'Hydra Crane Rental', 'hydra-crane.jpg',
  'Hydra Crane Rental Services in Mandoli Extension, New Delhi',
  'New Balaji Crane Service is very famous for providing best hydra crane rental services in mandoli extension, new delhi, india. Hydra crane rental charge.', [
  'New Balaji Crane Service specializes in providing reliable and efficient Hydra crane solutions, ideal for a wide range of lifting and handling tasks. Our Hydra cranes are renowned for their robustness, versatility, and ability to operate effectively in diverse environments, including construction sites, industrial facilities, and infrastructure projects.',
  'Our certified operators are highly trained and experienced in operating Hydra cranes, ensuring safe and precise handling of heavy loads. They adhere strictly to safety standards and best practices, guaranteeing smooth execution of your project with minimal downtime. At New Balaji Crane Service, we prioritize customer satisfaction and offer tailored solutions to meet specific project requirements.',
  'Equipped with advanced hydraulic technology, our Hydra cranes offer exceptional lifting capacity and maneuverability, making them suitable for tasks that require precise positioning and heavy lifting at height. Whether you need to lift equipment, materials, or components, our Hydra cranes provide dependable performance and efficiency.',
  'Choose New Balaji Crane Service for dependable, efficient, and safe Hydra crane services. Contact us today to discuss how we can support your next project or lifting operation with our top-quality equipment and skilled operators.']),
]

BLOGS = [  # slug, title, image, paragraphs
 ('crawler-crane-services-50-150-ton', 'Crawler Crane Services 50-150 Ton', '44531.png', [
  'When it comes to handling large-scale construction and industrial projects, reliable lifting equipment plays a major role. New Balaji Crane Service offers professional Crawler Crane Services 50-150 Ton designed to meet the demands of heavy-duty lifting with safety and precision. With years of industry experience, the company provides efficient crane solutions for infrastructure, factory setup, bridge construction, and industrial installations.',
  'The advanced crawler cranes are built to operate smoothly on rough and uneven surfaces, making them ideal for challenging project locations. From lifting heavy machinery to managing complex construction tasks, New Balaji Crane Service ensures timely execution with skilled operators and well-maintained equipment.']),
 ('truck-mounted-crane-rental', 'Truck Mounted Crane Rental', '83252.png', [
  'In today’s fast-moving construction and industrial sector, efficient lifting equipment is essential for completing projects safely and on time. New Balaji Crane Service provides dependable Truck Mounted Crane Rental solutions for construction sites, factories, warehouses, and infrastructure projects. Their advanced truck-mounted cranes are designed for easy mobility, quick setup, and high lifting performance.',
  'These cranes are ideal for transporting and lifting heavy materials in locations where flexibility and speed are important. With experienced operators and modern equipment, New Balaji Crane Service ensures smooth operations while maintaining strict safety standards. Whether it is machinery installation, material handling, or structural work, their crane rental services are tailored to meet different project requirements.']),
 ('all-terrain-crane-rental', 'All Terrain Crane Rental', '6553.png', [
  'Modern construction and industrial projects require powerful equipment that can perform efficiently in every environment. New Balaji Crane Service offers professional All Terrain Crane Rental solutions for industries that need strong lifting performance along with excellent mobility. These cranes are specially designed to operate smoothly on highways, rough terrains, and challenging construction sites.',
  'With advanced technology and high lifting capacity, all terrain cranes are ideal for bridge construction, plant installation, infrastructure development, and heavy machinery handling. New Balaji Crane Service provides well-maintained cranes operated by trained professionals who ensure safety, precision, and timely project completion.']),
 ('rough-terrain-crane-rental', 'Rough Terrain Crane Rental', '22284.png', [
  'Construction projects in difficult and uneven locations require powerful equipment that can handle demanding conditions with ease. New Balaji Crane Service provides trusted Rough Terrain Crane Rental services for industries involved in construction, infrastructure, mining, and industrial projects. These cranes are specially designed to work efficiently on rough, muddy, and uneven surfaces where standard cranes may struggle.',
  'Equipped with strong tires, advanced lifting systems, and excellent maneuverability, rough terrain cranes are perfect for handling heavy materials in challenging environments. New Balaji Crane Service offers well-maintained cranes operated by skilled professionals who focus on safety, accuracy, and timely project execution.']),
]

ABOUT = [
 'Founded in 2007, New Balaji Crane Service has been a cornerstone of the crane and lifting industry in Delhi for 17 years. Our unwavering commitment to safety, efficiency, and customer satisfaction has established us as a trusted partner for various sectors, including construction, infrastructure development, and heavy engineering.',
 'With a fleet of modern, well-maintained cranes, we provide reliable and precise lifting solutions for projects of all sizes. Our team of skilled operators and technicians brings years of experience to every job, ensuring timely and cost-effective execution. We pride ourselves on our ability to adapt to the unique requirements of each project, offering tailored solutions that meet and exceed client expectations.',
 'Over nearly two decades, New Balaji Crane Service has built strong, lasting relationships with our clients, who value our expertise, prompt response, and dedication to quality service. Our reputation for reliability and professionalism has made us a preferred choice in the industry.',
 "As we continue to grow and evolve, New Balaji Crane Service remains committed to embracing new technologies and maintaining the highest standards of safety and excellence. We are proud to contribute to Delhi's development and look forward to many more years of service and success.",
]
HOME_ABOUT = [
 'At New Balaji Crane Service, we have been proudly serving Delhi since 2007, offering top-notch crane and lifting solutions for a wide range of industries. With 17 years of experience, we have established ourselves as a reliable and professional provider dedicated to safety, efficiency, and customer satisfaction.',
 'Our extensive fleet of modern, well-maintained cranes is equipped to handle projects of all sizes with precision and reliability. Whether you are involved in construction, infrastructure development, or heavy engineering, our skilled operators and technicians bring their expertise to every job, ensuring that your project is completed on time and within budget.',
]
WHY = [
 ('Experienced and Professional Team', 'Our team is highly trained, with years of experience in operating and managing cranes for various types of projects.', '<circle cx="9" cy="8" r="4"/><path d="M2 21v-1a7 7 0 0 1 14 0v1M17 11l2 2 4-4"/>'),
 ('Wide Range of Cranes Available', 'We offer a diverse fleet of cranes, ensuring that we have the right equipment for any job, big or small.', '<path d="M4 21V5l9-3v4h7M4 9h9M13 6v15M20 6v6M18 12h4v3h-4zM2 21h14"/>'),
 ('Safety First', 'At New Bala Ji Crane Services, safety is our top priority. We follow strict safety protocols to protect our workers and clients.', '<path d="M12 2 4 5v6c0 5 3.4 9.3 8 11 4.6-1.7 8-6 8-11V5z"/><path d="m9 12 2 2 4-4"/>'),
 ('Affordable Rates', 'We provide competitive pricing with no hidden charges, ensuring that our services are cost-effective for all types of projects.', '<path d="M6 3h12M6 8h12M6 13l8.5 8M6 13h3a5 5 0 0 0 0-10"/>'),
 ('24/7 Availability', 'Our services are available round the clock, so you can count on us at any time, day or night.', I_CLOCK),
 ('Excellent Customer Support', 'Our customer support team is always ready to assist you with any queries or concerns, ensuring a smooth experience.', '<path d="M3 18v-6a9 9 0 0 1 18 0v6"/><path d="M21 19a2 2 0 0 1-2 2h-1v-6h3zM3 19a2 2 0 0 0 2 2h1v-6H3z"/>'),
]
LOGOS = ['7296eceb41fbd65811c698dfa3f659ad8761%20(1).png', '51901.png', '96162..jpg', '10852.png', '45843.png', '16074.png', '75345.png', '27286.png', '39445e0f9d194979731.Y3JvcCwyNzEzLDIxMjIsNzMsMTA3%20(1).png', '2202tata%20(1).png', '7506sam_india_built_well_private_limited_logo.png', '3303hcc-logo%20(1).png', '4241images%202%20(1).png', '5337Delhi-Jal-Board-Logo%20(1).png', '852Untitled%20design%20(1).png', '7226Untitled%20design%20(3)%20(1).png']
GALLERY = ['3496271661646%20(1)%20(1).jpg', '60685167depositphotos_189954350-stock-photo-heavy-duty-industrial-crane-operating%20(2)%20(1).jpg', '46188325stock-photo-industrial-construction-site-with-tower%20(1).jpg', '359446591%20(1).jpg', '422060652%20(1).jpg', '314857236%20(1).jpg', '963264123%20(2).jpg', '731881155%20(1).jpg', '2500155626359%20(1)%20(1).jpg', '899788137%20(1).jpg']
TESTIMONIALS = [
 ('Both the operator and rigger were very professional. It was great to see a safety professional visit the job site during the crane lift.', 'Simran Gaur'),
 ('You did a good job working with our crews. Thank you for your good service', 'Ritika Dubey'),
 ('They all did a great job!', 'Rekha Madan'),
 ('Operator was THE BEST! Very safe and qualified.', 'Ram Kumar'),
 ('Your crew was very professional and knowledgeable. They were very helpful in assisting us with the completion of our project.', 'Shree Kameeni Kapoor'),
]
SLIDES = ['8013DeWatermark.ai_1739872886230%20(1).jpg', '4006hydroulic%20(1).jpg', '5386mobile.jpg', '7463All%20Terrain%20(1).jpg']

# ---------------- shared layout ----------------
def page(path, key, title, desc, body):
    r = '../' * path.count('/')  # link prefix back to site root
    nav = [('index.html', 'home', 'Home'), ('about-us.html', 'about', 'About Us'), ('services.html', 'services', 'Services'),
           ('gallery.html', 'gallery', 'Gallery'), ('blog.html', 'blog', 'Blog')]
    sub = ''.join(f'<li><a href="{r}{s}.html">{e(n)}</a></li>' for s, n, *_ in SERVICES)
    items = ''.join(
        f'<li class="has-sub"><a href="{r}{h}"{" aria-current=page" if k == key else ""}>{t}</a><ul class="sub">{sub}</ul></li>' if k == 'services'
        else f'<li><a href="{r}{h}"{" aria-current=page" if k == key else ""}>{t}</a></li>' for h, k, t in nav)
    fsvc = ''.join(f'<li><a href="{r}{s}.html">{e(n)}</a></li>' for s, n, *_ in SERVICES)
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="icon" href="{LOGO}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}style.css">
</head>
<body>
<div class="topbar">
  <div class="wrap">
    <div><span>{icon(I_PIN, 15)} Mandoli Extension, New Delhi - 110093</span><span>{icon(I_CLOCK, 15)} 24/7 Available</span></div>
    <div><a href="tel:{PHONE_TEL}">{icon(I_PHONE, 15)} {PHONE}</a><a href="mailto:{EMAIL}">{icon(I_MAIL, 15)} {EMAIL}</a></div>
  </div>
</div>
<header>
  <div class="wrap">
    <a class="logo" href="{r}index.html" aria-label="New Balaji Crane Service home"><img src="{LOGO}" alt="New Balaji Crane Service logo" width="140" height="58"></a>
    <a class="hd-call" href="tel:{PHONE_TEL}" aria-label="Call {PHONE}">{icon(I_PHONE, 20)}</a>
    <button class="menu-btn" aria-label="Open menu" aria-expanded="false" aria-controls="nav"><span></span></button>
    <nav id="nav">
      <ul>{items}<li><a class="btn" href="{r}contact-us.html"{" aria-current=page" if key == "contact" else ""}>Contact Us</a></li></ul>
    </nav>
  </div>
</header>
<main>
{body}
</main>
<footer>
  <div class="wrap">
    <div class="top">
      <div>
        <span class="logo-f"><img src="{LOGO}" alt="New Balaji Crane Service" width="116" height="48" loading="lazy"></span>
        <p>Truck mounted crane rental, rough terrain crane rental and all terrain crane rental services in Mandoli Extension, New Delhi, India.</p>
        <ul class="f-contact">
          <li>{icon(I_PIN, 16)} <span>{ADDRESS}</span></li>
          <li>{icon(I_PHONE, 16)} <a href="tel:{PHONE_TEL}">{PHONE}</a></li>
          <li>{icon(I_MAIL, 16)} <a href="mailto:{EMAIL}">{EMAIL}</a></li>
        </ul>
      </div>
      <div><h4>Services</h4><ul>{fsvc}</ul></div>
      <div><h4>Quick Links</h4><ul>
        <li><a href="{r}index.html">Home</a></li>
        <li><a href="{r}about-us.html">About Us</a></li>
        <li><a href="{r}services.html">Services</a></li>
        <li><a href="{r}gallery.html">Gallery</a></li>
        <li><a href="{r}blog.html">Blog</a></li>
        <li><a href="{r}contact-us.html">Contact Us</a></li>
        <li><a href="{r}site-map.html">Site Map</a></li>
        <li><a href="https://www.newbalajicraneservice.com/webmail">Webmail Login</a></li>
      </ul></div>
    </div>
    <div class="bottom">
      <span>&copy; Copyright 2024-2026 - All Rights Reserved by New Balaji Crane Service</span>
    </div>
  </div>
</footer>
<div class="float">
  <a class="wa" href="{WA}" aria-label="Chat on WhatsApp">{icon(I_WA, 28, fill=True)}</a>
  <a class="call" href="tel:{PHONE_TEL}" aria-label="Call {PHONE}">{icon(I_PHONE, 24)}</a>
</div>
<div class="lightbox" id="lb" role="dialog" aria-label="Image preview"><img alt=""></div>
<script src="{r}script.js"></script>
</body>
</html>
'''
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    return path

def banner(title, crumbs, r=''):
    trail = ''.join(f'<li><a href="{r}{h}">{e(t)}</a></li>' for h, t in crumbs)
    return f'''<section class="page-hero" style="background-image:linear-gradient(rgba(14,16,20,.82),rgba(14,16,20,.82)),url('{HERO_BG}')">
  <div class="wrap"><h1>{e(title)}</h1>
  <ol class="crumbs"><li><a href="{r}index.html">Home</a></li>{trail}<li aria-current="page">{e(title)}</li></ol></div>
</section>'''

def contact_strip():
    return f'''<section class="strip"><div class="wrap">
  <a href="https://www.google.com/maps/search/?api=1&query=Mandoli+Extension+New+Delhi+110093"><span class="ic">{icon(I_PIN)}</span><div><small>Address</small>{ADDRESS}</div></a>
  <a href="tel:{PHONE_TEL}"><span class="ic">{icon(I_PHONE)}</span><div><small>Call us 24/7</small>{PHONE}</div></a>
  <a href="mailto:{EMAIL}"><span class="ic">{icon(I_MAIL)}</span><div><small>Email</small>{EMAIL}</div></a>
</div></section>'''

def svc_cards(r=''):
    return ''.join(f'''<a class="card rv" href="{r}{s}.html">
  <div class="ph"><img src="{IMG}uploaded_files/{img}" alt="{e(n)}" loading="lazy" width="500" height="500"></div>
  <div class="bd"><h3>{e(n)}</h3><p>{e(ps[0])}</p><span class="more">Learn more &rarr;</span></div></a>''' for s, n, img, _, _, ps in SERVICES)

def gallery_grid():
    return '<div class="gallery-grid" data-lightbox>' + ''.join(
        f'<a href="{IMG}gallery_images/{g}" class="rv"><img src="{IMG}gallery_images/{g}" alt="Crane project photo" loading="lazy" width="400" height="400"></a>' for g in GALLERY) + '</div>'

def why_section():
    items = ''.join(f'<div class="why-item rv"><div class="ic">{icon(ic, 24)}</div><h3>{t}</h3><p>{d}</p></div>' for t, d, ic in WHY)
    return f'''<section class="why"><div class="wrap">
  <p class="eyebrow">Why Choose Us</p>
  <h2 class="title">Why customers should choose New Bala Ji Crane Services</h2>
  <p class="intro">We ensure prompt and efficient crane services, meeting deadlines and client expectations.</p>
  <div class="why-grid">{items}</div></div></section>'''

def cta():
    return f'''<section class="cta" style="background-image:linear-gradient(rgba(20,23,28,.85),rgba(20,23,28,.85)),url('{HERO_BG}')"><div class="wrap">
  <h2>We offer a wide variety of crane rentals and crane service.</h2>
  <a class="btn" href="contact-us.html">Contact Us!</a></div></section>'''

def sidebar(r, current=None, blog=False):
    lst = BLOGS if blog else SERVICES
    base = f'{r}blogs/' if blog else r
    links = ''.join(f'<li><a href="{base}{x[0]}.html"{" aria-current=page" if x[0] == current else ""}>{e(x[1])}</a></li>' for x in lst)
    return f'''<aside class="side">
  <div class="side-box"><h3>{"Recent Posts" if blog else "Our Services"}</h3><ul class="side-list">{links}</ul></div>
  <div class="side-box dark"><h3>Need a crane?</h3><p>Our services are available round the clock, so you can count on us at any time, day or night.</p>
    <a class="btn" href="tel:{PHONE_TEL}">{icon(I_PHONE, 18)} {PHONE}</a>
    <a class="btn wa-btn" href="{WA}">{icon(I_WA, 18, fill=True)} WhatsApp</a></div>
</aside>'''

built = []

# ---- home ----
slides = ''.join(f'<img{" class=on" if i == 0 else ""} src="{IMG}flash_images/{s}" alt=""{"" if i == 0 else " loading=lazy"}>' for i, s in enumerate(SLIDES))
logos = ''.join(f'<img src="{IMG}our_client/{l}" alt="{"Client logo" if i < len(LOGOS) else ""}" loading="lazy" width="130" height="130">' for i, l in enumerate(LOGOS + LOGOS))
testi = ''.join(f'<figure class="t-card rv{" wide" if i == 4 else ""}"><p>{e(q)}</p><b>{e(n)}</b><small>Client</small></figure>' for i, (q, n) in enumerate(TESTIMONIALS))
built.append(page('index.html', 'home', 'Truck Mounted Crane & Terrain Crane Rental Services in New Delhi',
 'New Balaji Crane Service - Truck mounted crane rental, rough terrain crane rental. All terrain crane rental services in Mandoli Extension, New Delhi, India.', f'''
<section class="hero">
  <div class="slides" aria-hidden="true">{slides}</div>
  <div class="wrap">
    <p class="eyebrow" style="color:var(--amber)">Welcomes You</p>
    <h1>New Balaji <em>Crane</em> Service</h1>
    <p class="lead">We offer a wide variety of crane rentals and crane service &mdash; proudly serving Delhi since 2007.</p>
    <div class="actions"><a class="btn" href="services.html">Our Services &rarr;</a><a class="btn ghost" href="tel:{PHONE_TEL}">Call {PHONE}</a></div>
  </div>
  <div class="dots" aria-label="Slides"></div>
</section>
<div class="stats"><div class="wrap">
  <div><b>2007</b><small>Serving since</small></div><div><b>17+</b><small>Years experience</small></div>
  <div><b>9</b><small>Crane services</small></div><div><b>24/7</b><small>Availability</small></div>
</div></div>
<section class="about"><div class="wrap">
  <div class="about-img rv"><img src="{IMG}static_files/80781.png" alt="New Balaji Crane Service" width="750" height="600" loading="lazy"></div>
  <div class="rv"><p class="eyebrow">About Us</p><h2 class="title">Reliable crane &amp; lifting solutions in Delhi</h2>
  {''.join(f'<p>{e(p)}</p>' for p in HOME_ABOUT)}<a class="btn" href="about-us.html">Read More</a></div>
</div></section>
<section class="services"><div class="wrap">
  <div class="sec-head"><div><p class="eyebrow">Services</p><h2 class="title">Crane rental services</h2></div><a class="btn" href="services.html">View All</a></div>
  <div class="grid">{svc_cards()}</div>
</div></section>
{cta()}
{why_section()}
<section class="clients"><div class="wrap"><p class="eyebrow">Clients</p><h2 class="title">Our clients</h2></div>
  <div class="marquee"><div class="track">{logos}</div></div></section>
<section class="gallery"><div class="wrap">
  <div class="sec-head"><div><p class="eyebrow">Projects</p><h2 class="title">Our gallery</h2></div><a class="btn" href="gallery.html">Full Gallery</a></div>
  {gallery_grid()}
</div></section>
<section class="testi"><div class="wrap"><p class="eyebrow">Testimonial</p><h2 class="title">What our clients say</h2><div class="t-grid">{testi}</div></div></section>
<section class="contact"><div class="wrap">
  <div class="rv"><p class="eyebrow">Contact</p><h2 class="title">Get in touch</h2>
    <ul class="c-list">
      <li><span class="ic">{icon(I_PIN)}</span><div><small>Address</small>New Balaji Crane Service<br>{ADDRESS}</div></li>
      <li><span class="ic">{icon(I_PHONE)}</span><div><small>Phone</small><a href="tel:{PHONE_TEL}">{PHONE}</a></div></li>
      <li><span class="ic">{icon(I_MAIL)}</span><div><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
    </ul></div>
  <div class="map rv"><iframe title="Map: New Balaji Crane Service" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="{MAP}"></iframe></div>
</div></section>'''))

# ---- about ----
built.append(page('about-us.html', 'about', 'Pick And Carry Crane Rental Services in Mandoli Extension, New Delhi',
 'New Balaji Crane Service - Pick and carry crane rental services in mandoli extension, new delhi, india. Boom lift crane rental services at reasonable charge.', f'''
{banner('About Us', [])}
<section class="about"><div class="wrap">
  <div class="about-img rv"><img src="{IMG}static_files/80781.png" alt="New Balaji Crane Service" width="750" height="600"></div>
  <div class="rv"><p class="eyebrow">Since 2007</p><h2 class="title">About New Balaji Crane Service</h2>{''.join(f'<p>{e(p)}</p>' for p in ABOUT)}</div>
</div></section>
{why_section()}
{contact_strip()}'''))

# ---- services list ----
built.append(page('services.html', 'services', 'Hydraulic Telescopic Crane Rental Services in New Delhi',
 'New Balaji Crane Service - Truck mounted boom lift crane rental, hydraulic telescopic crane rental, hydra crane rental services in Mandoli Extension, New Delhi, India.', f'''
{banner('Services', [])}
<section class="services"><div class="wrap"><div class="grid">{svc_cards()}</div></div></section>
{cta()}'''))

# ---- each service ----
for s, n, img, t, d, ps in SERVICES:
    built.append(page(f'{s}.html', 'services', t, d, f'''
{banner(n, [('services.html', 'Services')])}
<section class="detail"><div class="wrap">
  <article class="rv">
    <img class="detail-img" src="{IMG}uploaded_files/{img}" alt="{e(n)}" width="500" height="500">
    <h2 class="title">{e(n)}</h2>{''.join(f'<p>{e(p)}</p>' for p in ps)}
    <div class="actions"><a class="btn" href="contact-us.html">Enquire Now</a><a class="btn outline" href="tel:{PHONE_TEL}">Call {PHONE}</a></div>
  </article>
  {sidebar('', s)}
</div></section>
{contact_strip()}'''))

# ---- gallery ----
built.append(page('gallery.html', 'gallery', 'Gallery - New Balaji Crane Service | Mandoli Extension, New Delhi',
 'Gallery - New Balaji Crane Service | Mandoli Extension, New Delhi', f'''
{banner('Gallery', [])}
<section class="gallery"><div class="wrap">{gallery_grid()}</div></section>'''))

# ---- blog list + posts ----
cards = ''.join(f'''<a class="card rv" href="blogs/{s}.html">
  <div class="ph"><img src="{IMG}blog_images/{img}" alt="{e(t)}" loading="lazy"></div>
  <div class="bd"><h3>{e(t)}</h3><p>{e(ps[0])}</p><span class="more">Read more &rarr;</span></div></a>''' for s, t, img, ps in BLOGS)
built.append(page('blog.html', 'blog', 'New Balaji Crane Service Blog', 'New Balaji Crane Service Blog', f'''
{banner('Blog', [])}
<section class="services"><div class="wrap"><div class="grid two">{cards}</div></div></section>'''))
for s, t, img, ps in BLOGS:
    built.append(page(f'blogs/{s}.html', 'blog', t, ps[0][:150] + '...', f'''
{banner(t, [('blog.html', 'Blog')], '../')}
<section class="detail"><div class="wrap">
  <article class="rv">
    <img class="detail-img wide" src="{IMG}blog_images/{img}" alt="{e(t)}">
    <h2 class="title">{e(t)}</h2>{''.join(f'<p>{e(p)}</p>' for p in ps)}
    <div class="actions"><a class="btn" href="../contact-us.html">Contact Us</a><a class="btn outline" href="../blog.html">&larr; All posts</a></div>
  </article>
  {sidebar('../', s, blog=True)}
</div></section>'''))

# ---- contact ----
built.append(page('contact-us.html', 'contact', 'Contact New Balaji Crane Service +91-9871181494 | New Delhi',
 'Contact New Balaji Crane Service +91-9871181494. Also contact via whatsapp, chat, enquiry form, email. We are located in Mandoli Extension, New Delhi, India.', f'''
{banner('Contact Us', [])}
<section class="contact"><div class="wrap">
  <div class="rv"><p class="eyebrow">Contact</p><h2 class="title">New Balaji Crane Service</h2>
    <ul class="c-list">
      <li><span class="ic">{icon(I_PIN)}</span><div><small>Address</small>{ADDRESS}</div></li>
      <li><span class="ic">{icon(I_PHONE)}</span><div><small>Phone</small><a href="tel:{PHONE_TEL}">{PHONE}</a></div></li>
      <li><span class="ic">{icon(I_MAIL)}</span><div><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
    </ul></div>
  <form class="enquiry rv" id="enquiry">
    <h3>Send an enquiry</h3>
    <div class="row2">
      <label>Name<input name="userName" required autocomplete="name"></label>
      <label>Phone<input name="userPhone" type="tel" required pattern="[0-9+ -]{{10,15}}" autocomplete="tel"></label>
    </div>
    <label>Email<input name="userEmail" type="email" autocomplete="email"></label>
    <label>Subject<input name="userSubject" required></label>
    <label>Message<textarea name="userMessage" rows="5" required></textarea></label>
    <button class="btn" type="submit">{icon(I_WA, 18, fill=True)} Send on WhatsApp</button>
    <p class="form-note">Opens WhatsApp with your message ready to send to {PHONE}.</p>
  </form>
</div></section>
<section class="map-full"><iframe title="Map: New Balaji Crane Service" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="{MAP}"></iframe></section>'''))

# ---- site map ----
def sm(items): return '<ul>' + ''.join(f'<li><a href="{h}">{e(t)}</a></li>' for h, t in items) + '</ul>'
built.append(page('site-map.html', 'sitemap', 'Site Map - New Balaji Crane Service', 'Site Map - New Balaji Crane Service', f'''
{banner('Site Map', [])}
<section><div class="wrap sitemap">
  <div><h3>Pages</h3>{sm([('index.html', 'Home'), ('about-us.html', 'About Us'), ('services.html', 'Services'), ('gallery.html', 'Gallery'), ('blog.html', 'Blog'), ('contact-us.html', 'Contact Us')])}</div>
  <div><h3>Services</h3>{sm([(s + '.html', n) for s, n, *_ in SERVICES])}</div>
  <div><h3>Blog</h3>{sm([('blogs/' + s + '.html', t) for s, t, *_ in BLOGS])}</div>
</div></section>'''))

# self-check: every relative link in every built page points to a file we built
import re
for p in built:
    for href in re.findall(r'href="([^"#:]+\.html)"', open(p, encoding='utf-8').read()):
        target = os.path.normpath(os.path.join(os.path.dirname(p), href))
        assert os.path.exists(target), f'{p}: broken link {href}'
print(f'built {len(built)} pages, all internal links OK')
