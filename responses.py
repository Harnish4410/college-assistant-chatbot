def get_college_reply(user_input):
    user_input = user_input.lower()

    if "admission" in user_input:
        return "Admissions are open from May to July every year. You can apply online through the official college website."
    elif "courses" in user_input or "departments" in user_input:
        return "We offer B.Tech, M.Tech, MBA, and MCA programs across CSE, ECE, EEE, MECH, and CIVIL departments."
    elif "placement" in user_input:
        return "Our placement cell partners with companies like TCS, Infosys, Wipro, and Amazon. The average placement rate is 85%."
    elif "library" in user_input:
        return "The library is open from 8 AM to 8 PM and provides both physical and digital resources."
    elif "hostel" in user_input:
        return "Yes, separate hostels are available for boys and girls with 24x7 Wi-Fi and mess facilities."
    elif "college name" in user_input or "about college" in user_input:
        return "Our college is ABC Institute of Technology, an autonomous institution affiliated with JNTU and accredited by NAAC with A+ grade."
    elif "faculty" in user_input:
        return "Our faculty are well-qualified and many hold Ph.D. degrees from reputed universities."
    elif "fee" in user_input or "fees" in user_input:
        return "The annual tuition fee varies by course. For B.Tech, it’s around ₹85,000 per year."
    elif "contact" in user_input:
        return "You can reach us at +91-9876543210 or email info@abc.edu.in."
    else:
        return None
