import sys;sys.path.insert(0,'/home/user/youtube-videos/longform/voices')
from scene import act
W='/tmp/claude-0/s/919141991373/scratchpad/zero/'
DON,RY,J,T='8IbUB2LiiCZ85IJAHNnZ','rU18Fk3uSDhmg5Xh41o4','yl2ZDV1MzN4HbQJbMihG','Xb7hH8MSUJpSbSDYk0k2'
def part1(N):return[(N,"[quietly tense, like a thriller] You're twelve years old, and the most important judge in the country has just asked you a question."),
(J,"[grave, booming] Did this man steal the cheese?"),
(N,"[hushed] Nobody in the room breathes. [dry] It's a very big cheese. [tense] You look at the man. You look at the judge. And you say... [calm, sure] No."),
(J,"[delighted] Well, that settles it. Let him go!"),
(N,"[amused, sharing a secret] Everybody claps. And nobody asks you how you know. Which is lucky. Because you've never seen him before. [deadpan] You came in to use the toilet.")]
def part2(N):return[(N,"[curious, leaning in] So why did they believe you? [pause] Look up."),
(N,"[building wonder] In this world, everybody's got a number over their head. It counts every lie you've ever told. One lie..."),
(N,"One more on the number. [serious] And it never, ever goes down."),
(N,"[matter-of-fact] The judge has got three thousand. The Prime Minister's got nineteen thousand, and he wears a very tall hat. [slow, proud] You've got zero. Everybody thinks you've never told a lie in your life. [deadpan] You told four before breakfast."),
(T,"[stern] Where's your homework?"),
(N,"[sweet, innocent] My dog ate it."),
(T,"[heartbroken] Oh no. Is the dog all right?"),
(N,"[brave, sad] He's being very brave."),
(N,"[dry] The whole class makes him a card. You haven't got a dog.")]
if __name__=='__main__':
    from concurrent.futures import ThreadPoolExecutor as E
    with E(2) as p:
        a=p.submit(act,part1(DON)+part2(DON),W+'don');b=p.submit(act,part1(RY)[:3],W+'ryan')
        for n,x in(('don',a),('ryan',b)):print(n,[(s['dialogue_input_index'],round(s['start_time_seconds'],2),round(s['end_time_seconds'],2)) for s in x.result()])
